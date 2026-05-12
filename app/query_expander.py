class MockGenerativeModel:

    def generate_content(self, query: str):

        query = query.lower()

        expansion_map = {

            "peak load":
                "high traffic scalability autoscaling concurrent users throughput load balancing",

            "latency":
                "response time caching optimization GPU batching inference performance",

            "failure":
                "fault tolerance replication redundancy recovery resiliency",

            "security":
                "authentication authorization JWT encryption access control"
        }

        expanded_query = query

        for keyword, expansion in expansion_map.items():

            if keyword in query:

                expanded_query += " " + expansion

        return expanded_query