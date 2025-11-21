from codebase_reader import CodebaseReader
from llm_integration import LLMIntegration
from knowledge_extractor import KnowledgeExtractor
from utils import save_to_json
import os

REPO_URL = "https://github.com/janjakovacevic/SakilaProject"
LOCAL_PATH = "repo"
OUTPUT_JSON = "extracted_knowledge.json"

def main():
    # Step 1: Clone and ingest codebase
    reader = CodebaseReader(REPO_URL, LOCAL_PATH)
    ingest_file = reader.clone_and_ingest()

    # Step 2: Build LLM index
    llm = LLMIntegration(LOCAL_PATH)
    index = llm.build_index()

    # Step 3: Extract knowledge
    extractor = KnowledgeExtractor(index)
    knowledge = extractor.extract()
    save_to_json(knowledge, OUTPUT_JSON)
    print(f"Knowledge extracted to {OUTPUT_JSON}")

if __name__ == "__main__":
    main()
