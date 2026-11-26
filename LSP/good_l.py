from abc import ABC, abstractmethod
class ReadOnlyStorage(ABC):
    @abstractmethod
    def read(self, file_name):
        pass

class WriteStorage(ABC):
    @abstractmethod
    def write(self, file_name, type):
        pass

class FileStorage(WriteStorage):
    def write(self, file_name, type):
        print(f"Writing {type} data to file at {file_name}")

class ReadOnlyFileStorage(ReadOnlyStorage):
    def read(self, file_name):
        print(f"Reading data from file at {file_name}")

def read_data(storage: ReadOnlyStorage, file_name, type):
    storage.read(file_name)

def write_data(storage: WriteStorage, file_name, type):
    storage.write(file_name, type)

read_data(ReadOnlyFileStorage(), "data.txt", "text")  # Works fine
write_data(FileStorage(), "data.txt", "text")  # Works fine