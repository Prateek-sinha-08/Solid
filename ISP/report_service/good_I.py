from abc import ABC, abstractmethod
class Reader(ABC):
    @abstractmethod
    def read(self, file_path):
        pass

class Writer(ABC):
    @abstractmethod
    def write(self, file_path, data):
        pass

class FileReader(Reader):
    def read(self, file_path):
        # Implementation for reading a file
        print(f"Reading file from {file_path}.")
        return "File content"

class ReportingService(FileReader):

    def __init__(self, reader: FileReader):
        self.reader = reader

    def generate_report(self, file_path):
        # Implementation for reading a report file
        path = self.reader.read(file_path)
        print(f"Generating report from {file_path}.")

report = ReportingService(FileReader())
report.generate_report("report.txt")  # Works fine