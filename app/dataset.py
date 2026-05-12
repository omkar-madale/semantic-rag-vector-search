class DatasetLoader:

    @staticmethod
    def load_documents(file_path):

        with open(file_path, "r", encoding="utf-8") as file:

            text = file.read()

        documents = [doc.strip() for doc in text.split("\n") if doc.strip()]

        return documents