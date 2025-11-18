from llama_index.core import SimpleDirectoryReader, VectorStoreIndex

class LLMIntegration:
    def __init__(self, code_dir):
        self.code_dir = code_dir
        self.index = None

    def build_index(self):
        reader = SimpleDirectoryReader(self.code_dir)
        self.index = VectorStoreIndex.from_documents(reader.load_data())
        return self.index
