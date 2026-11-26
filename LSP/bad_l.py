from abc import ABC, abstractmethod
class Storage:
    @abstractmethod
    def save(self, file_name, type):
        pass

class FileStorage(Storage):
    def save(self, file_name, type):
        print(f"Saving {type} data to file at {file_name}")

class DatabaseStorage(Storage):
    def save(self, file_name, type):
        print(f"Saving {type} data to database with identifier {file_name}")

class ReadOnlyStorage(Storage):
    def save(self, file_name, type):
        raise Exception("read only storage cann't write data")

def save_data(storage: Storage, file_name, type):
    storage.save(file_name, type)

save_data(FileStorage(), "data.txt", "text")  # Works fine
save_data(DatabaseStorage(), "data_id_123", "text")  # Works fine
save_data(ReadOnlyStorage(), "data.txt", "text")  # Raises an exception, violating Liskov Substitution Principle