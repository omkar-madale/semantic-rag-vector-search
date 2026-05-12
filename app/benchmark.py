class RetrievalBenchmark:

    def __init__(self, retriever, query_expander):

        self.retriever = retriever

        self.query_expander = query_expander

    def compare_strategies(self, query):

        # Strategy A: Raw Query
        raw_results = self.retriever.retrieve(query)

        # Strategy B: Expanded Query
        expanded_query = self.query_expander.generate_content(query)

        expanded_results = self.retriever.retrieve(expanded_query)

        return {
            "query": query,
            "expanded_query": expanded_query,
            "strategy_a": raw_results,
            "strategy_b": expanded_results
        }