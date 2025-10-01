#region generated meta
import typing
class Inputs(typing.TypedDict):
    comparison_mode: typing.Literal["hash_values", "files"]
    hash1: str | None
    hash2: str | None
    file1: str | None
    file2: str | None
    algorithm: typing.Literal["MD5", "SHA-1", "SHA-256"]
class Outputs(typing.TypedDict):
    match: typing.NotRequired[bool]
    hash1: typing.NotRequired[str]
    hash2: typing.NotRequired[str]
    algorithm: typing.NotRequired[str]
    comparison_mode: typing.NotRequired[str]
#endregion

from oocana import Context
import hashlib
import os

def calculate_file_hash(file_path: str, algorithm: str) -> str:
    """Calculate hash value for a file"""
    algorithm_map = {
        "MD5": hashlib.md5,
        "SHA-1": hashlib.sha1,
        "SHA-256": hashlib.sha256
    }

    if algorithm not in algorithm_map:
        raise ValueError(f"Unsupported algorithm: {algorithm}")

    hash_func = algorithm_map[algorithm]()
    chunk_size = 8192

    with open(file_path, 'rb') as file:
        while chunk := file.read(chunk_size):
            hash_func.update(chunk)

    return hash_func.hexdigest()

def main(params: Inputs, context: Context) -> Outputs:
    """
    Compare hash values or calculate and compare hash values of two files

    Args:
        params: Input parameters
        context: OOMOL context object

    Returns:
        Comparison results
    """
    comparison_mode = params["comparison_mode"]
    algorithm = params["algorithm"]

    if comparison_mode == "hash_values":
        # Compare hash values directly
        hash1 = params.get("hash1")
        hash2 = params.get("hash2")

        if not hash1 or not hash2:
            raise ValueError("Both hash1 and hash2 are required for hash_values mode")

        # Normalize hash values (remove whitespace and convert to lowercase)
        hash1 = hash1.strip().lower()
        hash2 = hash2.strip().lower()

    elif comparison_mode == "files":
        # Calculate hash values for both files
        file1 = params.get("file1")
        file2 = params.get("file2")

        if not file1 or not file2:
            raise ValueError("Both file1 and file2 are required for files mode")

        # Check if files exist
        if not os.path.exists(file1):
            raise ValueError(f"File not found: {file1}")
        if not os.path.exists(file2):
            raise ValueError(f"File not found: {file2}")

        if not os.path.isfile(file1):
            raise ValueError(f"Path is not a file: {file1}")
        if not os.path.isfile(file2):
            raise ValueError(f"Path is not a file: {file2}")

        try:
            hash1 = calculate_file_hash(file1, algorithm)
            hash2 = calculate_file_hash(file2, algorithm)
        except Exception as e:
            raise ValueError(f"Error calculating hash: {str(e)}")

    else:
        raise ValueError(f"Invalid comparison_mode: {comparison_mode}. Must be 'hash_values' or 'files'")

    # Compare hash values
    match = hash1 == hash2

    # Display results
    if comparison_mode == "hash_values":
        results_text = f"""
## Hash Comparison Results

**Comparison Mode**: Hash Values
**Algorithm**: {algorithm}

**Hash 1**: `{hash1}`
**Hash 2**: `{hash2}`

**Result**: {"✅ **MATCH**" if match else "❌ **NO MATCH**"}
        """
    else:
        file1_name = os.path.basename(file1)
        file2_name = os.path.basename(file2)
        file1_size = os.path.getsize(file1)
        file2_size = os.path.getsize(file2)

        results_text = f"""
## Hash Comparison Results

**Comparison Mode**: Files
**Algorithm**: {algorithm}

**File 1**: {file1_name} ({file1_size:,} bytes)
**Path 1**: {file1}
**Hash 1**: `{hash1}`

**File 2**: {file2_name} ({file2_size:,} bytes)
**Path 2**: {file2}
**Hash 2**: `{hash2}`

**Result**: {"✅ **FILES MATCH**" if match else "❌ **FILES DO NOT MATCH**"}

{"The files have identical content." if match else "The files have different content."}
        """

    context.preview({
        "type": "markdown",
        "data": results_text.strip()
    })

    return {
        "match": match,
        "hash1": hash1,
        "hash2": hash2,
        "algorithm": algorithm,
        "comparison_mode": comparison_mode
    }