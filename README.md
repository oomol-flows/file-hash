# File Hash Verification Toolkit

A simple and powerful toolkit for verifying file integrity using cryptographic hash functions. This project provides easy-to-use building blocks for calculating and comparing file hash values, ensuring data integrity and detecting file changes.

## What This Project Does

This toolkit helps you verify that files haven't been tampered with or corrupted by calculating their digital "fingerprints" (hash values). It's like having a unique ID card for each file that changes if even a single character is modified.

### Key Use Cases

- **File Integrity Verification**: Ensure downloaded files haven't been corrupted
- **Data Security**: Detect unauthorized changes to important documents
- **Backup Verification**: Confirm your backup files are identical to originals
- **Software Distribution**: Verify software packages haven't been tampered with
- **Digital Forensics**: Document evidence integrity in investigations

## Available Building Blocks

### 1. File Hash Calculator 🧮

**What it does**: Calculates a unique hash value for any file

**Features**:
- Supports multiple hash algorithms: MD5, SHA-1, SHA-256
- Works with any file type and size
- Provides additional file information (size, algorithm used)

**When to use**:
- You need to create a "fingerprint" of a file
- You want to document the original state of important files
- You're distributing files and need to provide verification checksums

### 2. Hash Comparator 🔍

**What it does**: Compares hash values or files to determine if they're identical

**Features**:
- Two comparison modes:
  - Compare existing hash values directly
  - Calculate and compare hash values of two files
- Supports all major hash algorithms
- Provides clear match/no-match results

**When to use**:
- You need to verify if two files are identical
- You have hash values and want to compare them
- You want to check if a file has been modified

## How It Works

### Simple Example Workflow

1. **Calculate Hash**: Select a file → Choose algorithm (SHA-256 recommended) → Get unique hash value
2. **Compare Files**: Select two files → Choose algorithm → Get comparison result
3. **Verify Integrity**: Compare current hash with previously stored hash → Confirm file hasn't changed

### Practical Scenarios

**Scenario 1: Verifying Downloaded Software**
- Download software and its published hash value
- Calculate hash of downloaded file using Hash Calculator
- Compare with published hash using Hash Comparator
- If they match, the download is authentic and uncorrupted

**Scenario 2: Monitoring Important Documents**
- Calculate hash of important contracts/documents
- Store hash values securely
- Periodically recalculate hashes and compare
- Detect any unauthorized modifications immediately

**Scenario 3: Backup Verification**
- Before backup: Calculate hashes of original files
- After backup: Calculate hashes of backup files
- Compare hash values to ensure perfect copies

## Hash Algorithms Explained

### SHA-256 (Recommended)
- **Best for**: General use, high security requirements
- **Strength**: Very secure, widely trusted
- **Use when**: Security is important (most cases)

### SHA-1
- **Best for**: Legacy system compatibility
- **Strength**: Good security, older standard
- **Use when**: Working with older systems

### MD5
- **Best for**: Quick file identification (not security)
- **Strength**: Fast but not secure against attacks
- **Use when**: Speed matters more than security

## Getting Started

This is an OOMOL workflow project. To use these tools:

1. **Open OOMOL Platform**: Launch your OOMOL workflow environment
2. **Load Project**: Import this project into your workspace
3. **Create Workflow**: Build your verification process using the available blocks
4. **Run Process**: Execute your custom workflow to verify files

## Project Structure

```
├── flows/                  # Pre-built example workflows
├── tasks/                  # Individual building blocks
│   ├── hash_calculator/    # File hash calculation block
│   └── hash_comparator/    # Hash comparison block
└── README.md              # This documentation
```

## Example Workflows Included

### Hash Test Workflow
A demonstration workflow showing:
- How to calculate hashes with different algorithms
- How to compare hash values
- How to compare files directly

## Benefits for Non-Technical Users

- **No Programming Required**: Visual workflow builder
- **Drag & Drop Interface**: Easy to create custom verification processes
- **Reusable Blocks**: Build complex workflows from simple components
- **Automated Processing**: Set up once, run multiple times
- **Clear Results**: Easy-to-understand match/no-match outputs

## Security Best Practices

1. **Use SHA-256** for new projects (most secure)
2. **Store hash values securely** (separate from original files)
3. **Verify immediately** after file transfers
4. **Regular checks** for important files
5. **Document your process** for audit trails

## Support & Questions

For technical support or questions about using these workflows, consult your OOMOL platform documentation or contact your system administrator.

---

*This toolkit provides the building blocks for robust file verification workflows. Combine these components to create custom solutions for your specific data integrity needs.*