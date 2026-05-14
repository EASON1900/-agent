"""
RAG 评测脚本

评估指标：
1. 检索召回率 — 关键词是否出现在检索结果中
2. 回答关键词覆盖 — 生成的回答是否包含预期关键词
3. 延迟统计 — 检索+生成耗时
"""

import json
import time
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.rag_service import RagSummarizeService


def load_test_questions(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def evaluate_retrieval(rag: RagSummarizeService, questions: list[dict]) -> dict:
    """评估检索召回率"""
    total = len(questions)
    hits = 0
    details = []

    for item in questions:
        query = item["question"]
        docs = rag.retriever_docs(query)
        doc_text = " ".join(d.page_content for d in docs)

        keyword_hits = [
            kw for kw in item["keywords"] if kw.lower() in doc_text.lower()
        ]
        hit_rate = len(keyword_hits) / len(item["keywords"]) if item["keywords"] else 0
        has_any_hit = len(keyword_hits) > 0
        if has_any_hit:
            hits += 1

        details.append(
            {
                "question": query,
                "keyword_hits": keyword_hits,
                "hit_rate": round(hit_rate, 2),
                "any_hit": has_any_hit,
                "doc_count": len(docs),
            }
        )

    return {
        "total": total,
        "hits": hits,
        "recall": round(hits / total * 100, 1) if total else 0,
        "details": details,
    }


def evaluate_generation(rag: RagSummarizeService, questions: list[dict]) -> dict:
    """评估生成回答的关键词覆盖"""
    total = len(questions)
    coverages = []
    details = []

    for item in questions:
        query = item["question"]
        start = time.time()
        answer = rag.rag_summarize(query)
        elapsed = round(time.time() - start, 2)

        keyword_hits = [
            kw for kw in item["keywords"] if kw.lower() in answer.lower()
        ]
        coverage = (
            len(keyword_hits) / len(item["keywords"]) if item["keywords"] else 0
        )
        coverages.append(coverage)

        details.append(
            {
                "question": query,
                "answer_preview": answer[:100] + ("..." if len(answer) > 100 else ""),
                "keyword_hits": keyword_hits,
                "coverage": round(coverage, 2),
                "latency_sec": elapsed,
            }
        )

    return {
        "total": total,
        "avg_coverage": round(sum(coverages) / len(coverages) * 100, 1) if coverages else 0,
        "avg_latency_sec": round(sum(d["latency_sec"] for d in details) / len(details), 2) if details else 0,
        "details": details,
    }


def main():
    questions_path = os.path.join(os.path.dirname(__file__), "test_questions.json")
    report_path = os.path.join(os.path.dirname(__file__), "report.txt")

    print("=" * 60)
    print("RAG 评测系统 — 畅扫机器人智能客服")
    print("=" * 60)

    print("\n[1/3] 加载测试问题...")
    questions = load_test_questions(questions_path)
    print(f"  已加载 {len(questions)} 条测试问题")

    print("\n[2/3] 初始化 RAG 服务...")
    rag = RagSummarizeService()
    print("  RAG 服务就绪")

    print("\n[3/3] 执行评测...\n")

    # 检索评估
    print("—" * 40)
    print("检索召回率评估")
    print("—" * 40)
    retrieval_result = evaluate_retrieval(rag, questions)
    print(f"  总问题数: {retrieval_result['total']}")
    print(f"  召回达标数: {retrieval_result['hits']}")
    print(f"  检索召回率: {retrieval_result['recall']}%")

    for d in retrieval_result["details"]:
        status = "+" if d["hit_rate"] >= 0.3 else "-"
        print(f"  [{status}] {d['question'][:40]}... | 命中: {d['keyword_hits']}")

    # 生成评估
    print("\n" + "—" * 40)
    print("生成回答评估")
    print("—" * 40)
    gen_result = evaluate_generation(rag, questions)
    print(f"  总问题数: {gen_result['total']}")
    print(f"  平均关键词覆盖率: {gen_result['avg_coverage']}%")
    print(f"  平均延迟: {gen_result['avg_latency_sec']}s")

    for d in gen_result["details"]:
        status = "+" if d["coverage"] >= 0.3 else "-"
        print(f"  [{status}] {d['question'][:40]}... | 覆盖: {d['coverage']} | 延迟: {d['latency_sec']}s")

    # 写报告
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("RAG 评测报告\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"测试问题数: {len(questions)}\n")
        f.write(f"检索召回率: {retrieval_result['recall']}%\n")
        f.write(f"平均关键词覆盖率: {gen_result['avg_coverage']}%\n")
        f.write(f"平均延迟: {gen_result['avg_latency_sec']}s\n\n")

        f.write("—" * 40 + "\n检索详情\n" + "—" * 40 + "\n")
        for d in retrieval_result["details"]:
            f.write(f"  [{d['hit_rate']}] {d['question']} → 命中: {d['keyword_hits']}\n")

        f.write("\n" + "—" * 40 + "\n生成详情\n" + "—" * 40 + "\n")
        for d in gen_result["details"]:
            f.write(f"  [{d['coverage']}] {d['question']}\n")
            f.write(f"    回答: {d['answer_preview']}\n")
            f.write(f"    关键词覆盖: {d['keyword_hits']} | 延迟: {d['latency_sec']}s\n")

    print(f"\n评测报告已生成: {report_path}")

    print("\n" + "=" * 60)
    print("评测总结")
    print("=" * 60)
    print(f"  检索召回率:          {retrieval_result['recall']}%")
    print(f"  平均关键词覆盖率:    {gen_result['avg_coverage']}%")
    print(f"  平均生成延迟:        {gen_result['avg_latency_sec']}s")
    print(f"\n报告文件: {report_path}")


if __name__ == "__main__":
    main()
