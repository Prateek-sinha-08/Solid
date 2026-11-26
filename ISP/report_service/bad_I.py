"""
Here, the problem is actually is that the sub-class (ReportingService) knows why too much about the super-class
which is a violation of the Interface Segregation Principle (ISP). The ReportingService class should not depend
on the FileHandler class directly, as it only needs to read files for generating reports. Instead, it 
should depend on an interface that provides the necessary functionality for reading files.
"""

from abc import ABC, abstractmethod
class FileHandler():
    def read(self, file_path):
        pass

    def write(self, file_path, data):
        pass

    def delete(self, file_path):
        pass

    def rename(self, old_file_path, new_file_path):
        pass


class ReportingService(FileHandler):

    def __init__(self, dir: FileHandler):
        self.dir = dir

    def generate_report(self, file_path):
        # Implementation for reading a report file
        path = self.dir.read(file_path)
        print(f"Generating report from {file_path}.")



report_service = ReportingService(FileHandler())

report_service.generate_report("report.txt")  # Works fine


