import json

class KnowledgeExtractor:
    def __init__(self, index):
        self.index = index

    def extract(self):
        """
        Extracts project knowledge from the LLM index: overview, key methods, and complexity.
        """
        # Query the index for each knowledge type
        overview_query = "Provide a high-level overview of the project's purpose and functionality."
        methods_query = "List the key methods, their signatures, and a brief description for each."
        complexity_query = "Describe the code complexity and any noteworthy aspects."

        overview = self._query_index(overview_query)
        methods = self._query_index(methods_query)
        complexity = self._query_index(complexity_query)

        return {
            "overview": overview,
            "methods": methods,
            "complexity": complexity
        }

    def _query_index(self, query):
        """
        Helper to query the LLM index. Assumes index has a query method (e.g., llama-index).
        """
        if hasattr(self.index, 'query'):
            response = self.index.query(query)
            # Try to extract text from response (llama-index returns .response or .text)
            if hasattr(response, 'response'):
                return response.response
            elif hasattr(response, 'text'):
                return response.text
            else:
                return str(response)
        else:
            return "Index does not support querying."

