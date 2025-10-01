#region generated meta
import typing
class Inputs(typing.TypedDict):
    file_path: str
    algorithm: typing.Literal["MD5", "SHA-1", "SHA-256"]
class Outputs(typing.TypedDict):
    file_path: typing.NotRequired[str]
    algorithm: typing.NotRequired[str]
    hash_value: typing.NotRequired[str]
    file_size: typing.NotRequired[float]
#endregion

from oocana import Context
import hashlib
import os

def main(params: Inputs, context: Context) -> Outputs:
    """
    Calculate hash value for a file using specified algorithm

    Args:
        params: Input parameters containing file_path and algorithm
        context: OOMOL context object

    Returns:
        Hash calculation results including file info and hash value
    """
    file_path = params["file_path"]
    algorithm = params["algorithm"]

    # Check if file exists
    if not os.path.exists(file_path):
        raise ValueError(f"File not found: {file_path}")

    if not os.path.isfile(file_path):
        raise ValueError(f"Path is not a file: {file_path}")

    # Get file size
    file_size = os.path.getsize(file_path)

    # Select hash algorithm
    algorithm_map = {
        "MD5": hashlib.md5,
        "SHA-1": hashlib.sha1,
        "SHA-256": hashlib.sha256
    }

    if algorithm not in algorithm_map:
        raise ValueError(f"Unsupported algorithm: {algorithm}. Supported algorithms: {list(algorithm_map.keys())}")

    hash_func = algorithm_map[algorithm]()

    # Calculate hash by reading file in chunks to handle large files
    chunk_size = 8192  # 8KB chunks
    try:
        with open(file_path, 'rb') as file:
            while chunk := file.read(chunk_size):
                hash_func.update(chunk)

        hash_value = hash_func.hexdigest()

        # Display results
        results_text = f"""
## Hash Calculation Results

**File**: {os.path.basename(file_path)}
**Path**: {file_path}
**Size**: {file_size:,} bytes ({file_size / 1024:.2f} KB)
**Algorithm**: {algorithm}
**Hash Value**: `{hash_value}`
        """

        context.preview({
            "type": "markdown",
            "data": results_text.strip()
        })

        return {
            "file_path": file_path,
            "algorithm": algorithm,
            "hash_value": hash_value,
            "file_size": file_size
        }

    except PermissionError:
        raise ValueError(f"Permission denied reading file: {file_path}")
    except Exception as e:
        raise ValueError(f"Error reading file {file_path}: {str(e)}")