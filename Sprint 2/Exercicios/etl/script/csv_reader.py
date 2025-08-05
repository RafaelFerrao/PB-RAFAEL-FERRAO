from datetime import datetime
import io


class CSVReader:
    def __init__(self, file_path: str, sep: str = ",", read_only: bool = True):
        self.file = None
        self.file_path = file_path
        self.sep = sep
        self.read_only = read_only
        self.__file_size_in_bytes = None

    def log(func: callable):
        def wrapper(*args, **kwargs):

            message = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}]: Calling {func.__name__}()."

            if len(args) > 1:
                message += f" Args: {args[1:]}"

            if kwargs:
                message += f" Kwargs: {kwargs}"

            result = func(*args, **kwargs)

            date = datetime.now().strftime("%Y-%m-%d")
            with open(f"../logs/{date}.log", "a") as log_file:
                log_file.write(message + "\n")

            return result

        return wrapper

    @log
    def open(self):
        self.file = open(self.file_path, mode="r" if self.read_only else "r+")
        self.__file_size_in_bytes
        return self.file

    @log
    def close(self):
        if self.file:
            self.file.close()
            self.file = None

    def __enter__(self):
        print("Opening file...")

        self.open()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Closing file...")
        self.close()

    def __calculate_file_size(self):
        if self.file:
            # Go to the end of the file to determine size
            self.file.seek(0, io.SEEK_END)
            self.__file_size_in_bytes = self.file.tell()
            # Return to the beginning of the file for reading
            self.file.seek(0)

    def __is_float(self, value: str) -> bool:
        try:
            float(value)
            return True
        except ValueError:
            return False

    def get_headers(self) -> list:
        self.file.seek(0)
        header = self.file.readline().strip().split(self.sep)
        return [item.strip() for item in header]

    @property
    def formatted_file_size(self) -> str:
        self.__calculate_file_size()
        size = self.__file_size_in_bytes

        if size is None:
            return "Size not available"

        if size < 1024:
            return f"{size} B"
        elif size < 1024**2:
            return f"{size/1024:.2f} KB"
        elif size < 1024**3:
            return f"{size/1024**2:.2f} MB"
        else:
            return f"{size/1024**3:.2f} GB"

    @property
    def get_size(self) -> int:
        self.__calculate_file_size()
        return self.__file_size_in_bytes if self.__file_size_in_bytes is not None else 0

    def split_csv_line(self, line: str) -> list:
        fields = []
        current = ""
        in_quotes = False

        for char in line:
            if char == '"':
                in_quotes = not in_quotes
            elif char == "," and not in_quotes:
                fields.append(current.strip().strip('"'))
                current = ""
            else:
                current += char

        fields.append(current.strip().strip('"'))
        return fields

    @log
    def to_list(
        self,
        nums_as_float: bool = False,
        include_headers: bool = False,
        standalone_headers: bool = False,
    ) -> list:

        content = []
        headers = self.get_headers()

        content = self.file.read().strip().splitlines()

        content = [self.split_csv_line(line) for line in content]

        content = [[item.strip() for item in line] for line in content]

        if nums_as_float:
            content = [
                [float(item) if self.__is_float(item) else item for item in line]
                for line in content
            ]

        if include_headers:
            content.insert(0, headers)

        if standalone_headers:
            return content, headers
        else:
            return content

    @log
    def to_dict(
        self,
        nums_as_float: bool = False,
        include_headers: bool = False,
    ) -> list:

        content = self.to_list(
            nums_as_float=nums_as_float, include_headers=include_headers
        )

        if include_headers:
            headers = content[0]
            data = content[1:]
        else:
            headers = self.get_headers()
            data = content

        return [dict(zip(headers, line)) for line in data if len(line) == len(headers)]