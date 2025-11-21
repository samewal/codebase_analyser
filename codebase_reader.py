import os
from gitingest import ingest

class CodebaseReader:
    def __init__(self, repo_url, local_path):
        self.repo_url = repo_url
        self.local_path = local_path

    def clone_and_ingest(self):
        # Set output to a file, and use the real cloned repo dir for LLM
        output_file = os.path.join(self.local_path, "repo.json")
        os.makedirs(self.local_path, exist_ok=True)
        summary, tree, content = ingest(self.repo_url, output=output_file)
        return output_file
