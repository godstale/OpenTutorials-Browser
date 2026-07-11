#!/usr/bin/env python3
import os
import sys
import json
import subprocess
import zipfile
import tempfile
import shutil

def run_validator(args):
    cmd = [sys.executable, "tools/validate_index.py"] + args
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return result.returncode, result.stdout, result.stderr

def main():
    print("[*] Starting validation script automated test suite...")
    
    # Create temporary directory for test files
    test_dir = tempfile.mkdtemp()
    print(f"[*] Created temporary test directory: {test_dir}")
    
    # Copy schema file to temp dir structure if needed, or reference original
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    schema_path = os.path.join(repo_root, "schemas", "course-index.schema.json")
    
    # Paths for mock files
    empty_json_path = os.path.join(test_dir, "mock_empty.json")
    valid_json_path = os.path.join(test_dir, "mock_valid.json")
    invalid_schema_json_path = os.path.join(test_dir, "mock_invalid_schema.json")
    invalid_link_json_path = os.path.join(test_dir, "mock_invalid_link.json")
    invalid_zip_json_path = os.path.join(test_dir, "mock_invalid_zip.json")
    duplicate_slug_json_path = os.path.join(test_dir, "mock_duplicate_slug.json")
    
    # Create dummy zip file
    dummy_zip_path = os.path.join(test_dir, "dummy_course.zip")
    with zipfile.ZipFile(dummy_zip_path, 'w') as zf:
        zf.writestr("package-manifest.json", json.dumps({"title": "Test Course", "version": "1.0.0"}))
        
    # Create invalid (corrupted) zip file
    corrupt_zip_path = os.path.join(test_dir, "corrupt_course.zip")
    with open(corrupt_zip_path, 'w') as f:
        f.write("This is not a zip file content.")

    # 1. Generate empty mock JSON
    empty_data = {
        "$schema": os.path.relpath(schema_path, test_dir).replace('\\', '/'),
        "version": "1.0.0",
        "lastUpdated": "2026-07-11T12:00:00Z",
        "courses": []
    }
    with open(empty_json_path, 'w', encoding='utf-8') as f:
        json.dump(empty_data, f, indent=2)

    # 2. Generate valid populated mock JSON (using reachable github raw URL and local zip path)
    valid_data = {
        "$schema": os.path.relpath(schema_path, test_dir).replace('\\', '/'),
        "version": "1.0.0",
        "lastUpdated": "2026-07-11T12:00:00Z",
        "courses": [
            {
                "slug": "python-basic",
                "title": "Python 기초 마스터",
                "description": "파이썬 프로그래밍 언어의 기초 문법과 알고리즘을 학습하는 입문 과정입니다.",
                "version": "1.0.2",
                "author": "Vivo Academy",
                "category": "Programming",
                "tags": ["Python", "Coding", "Beginner"],
                "target_age": "전연령",
                "thumbnail": "https://www.google.com",
                "downloadUrl": "https://www.google.com",
                "packageManifestUrl": "https://www.google.com",
                "fileSize": 1245080,
                "published": True
            },
            {
                "slug": "local-course",
                "title": "로컬 강좌 테스트",
                "description": "로컬 ZIP 파일 경로를 검사하기 위한 테스트 강좌입니다.",
                "version": "1.0.0",
                "category": "Programming",
                "target_age": "성인",
                "downloadUrl": os.path.relpath(dummy_zip_path, test_dir).replace('\\', '/')
            }
        ]
    }
    with open(valid_json_path, 'w', encoding='utf-8') as f:
        json.dump(valid_data, f, indent=2)

    # 3. Generate invalid schema mock JSON (missing target_age)
    invalid_schema_data = {
        "$schema": os.path.relpath(schema_path, test_dir).replace('\\', '/'),
        "version": "1.0.0",
        "lastUpdated": "2026-07-11T12:00:00Z",
        "courses": [
            {
                "slug": "python-basic",
                "title": "Python 기초 마스터",
                "description": "파이썬 프로그래밍 언어의 기초 문법과 알고리즘을 학습하는 입문 과정입니다.",
                "version": "1.0.2",
                "category": "Programming",
                # missing target_age
                "downloadUrl": "https://raw.githubusercontent.com/godstale/OpenTutorials-Browser/main/courses.json"
            }
        ]
    }
    with open(invalid_schema_json_path, 'w', encoding='utf-8') as f:
        json.dump(invalid_schema_data, f, indent=2)

    # 4. Generate invalid link mock JSON (unreachable URL)
    invalid_link_data = {
        "$schema": os.path.relpath(schema_path, test_dir).replace('\\', '/'),
        "version": "1.0.0",
        "lastUpdated": "2026-07-11T12:00:00Z",
        "courses": [
            {
                "slug": "python-basic",
                "title": "Python 기초 마스터",
                "description": "파이썬 프로그래밍 언어의 기초 문법과 알고리즘을 학습하는 입문 과정입니다.",
                "version": "1.0.2",
                "category": "Programming",
                "target_age": "전연령",
                "downloadUrl": "https://raw.githubusercontent.com/godstale/OpenTutorials-Browser/main/non-existent-url-path-12345.zip"
            }
        ]
    }
    with open(invalid_link_json_path, 'w', encoding='utf-8') as f:
        json.dump(invalid_link_data, f, indent=2)

    # 5. Generate invalid zip mock JSON (corrupted local zip file)
    invalid_zip_data = {
        "$schema": os.path.relpath(schema_path, test_dir).replace('\\', '/'),
        "version": "1.0.0",
        "lastUpdated": "2026-07-11T12:00:00Z",
        "courses": [
            {
                "slug": "corrupt-course",
                "title": "손상된 로컬 강좌",
                "description": "손상된 ZIP 파일 경로를 검사하기 위한 테스트 강좌입니다.",
                "version": "1.0.0",
                "category": "Programming",
                "target_age": "성인",
                "downloadUrl": os.path.relpath(corrupt_zip_path, test_dir).replace('\\', '/')
            }
        ]
    }
    with open(invalid_zip_json_path, 'w', encoding='utf-8') as f:
        json.dump(invalid_zip_data, f, indent=2)

    # 6. Generate duplicate slug mock JSON
    duplicate_slug_data = {
        "$schema": os.path.relpath(schema_path, test_dir).replace('\\', '/'),
        "version": "1.0.0",
        "lastUpdated": "2026-07-11T12:00:00Z",
        "courses": [
            {
                "slug": "python-basic",
                "title": "Python 기초 마스터 1",
                "description": "파이썬 프로그래밍 언어의 기초 문법과 알고리즘을 학습하는 입문 과정입니다.",
                "version": "1.0.2",
                "category": "Programming",
                "target_age": "전연령",
                "downloadUrl": os.path.relpath(dummy_zip_path, test_dir).replace('\\', '/')
            },
            {
                "slug": "python-basic",
                "title": "Python 기초 마스터 2",
                "description": "파이썬 프로그래밍 언어의 기초 문법과 알고리즘을 학습하는 입문 과정입니다.",
                "version": "1.0.2",
                "category": "Programming",
                "target_age": "전연령",
                "downloadUrl": os.path.relpath(dummy_zip_path, test_dir).replace('\\', '/')
            }
        ]
    }
    with open(duplicate_slug_json_path, 'w', encoding='utf-8') as f:
        json.dump(duplicate_slug_data, f, indent=2)

    tests_failed = 0

    # Test Case 1: Empty JSON (Should Pass)
    print("\n--- Test Case 1: Empty JSON (Expected: PASS) ---")
    code, stdout, stderr = run_validator([empty_json_path])
    print(f"Exit Code: {code}")
    if code != 0 or "[SUCCESS]" not in stdout:
        print("[FAIL] Test Case 1 did not pass as expected.")
        print(f"stdout:\n{stdout}\nstderr:\n{stderr}")
        tests_failed += 1
    else:
        print("[PASS] Test Case 1 passed successfully.")

    # Test Case 2: Valid Populated JSON (Expected: PASS)
    print("\n--- Test Case 2: Valid Populated JSON (Expected: PASS) ---")
    code, stdout, stderr = run_validator([valid_json_path])
    print(f"Exit Code: {code}")
    if code != 0 or "[SUCCESS]" not in stdout:
        print("[FAIL] Test Case 2 did not pass as expected.")
        print(f"stdout:\n{stdout}\nstderr:\n{stderr}")
        tests_failed += 1
    else:
        print("[PASS] Test Case 2 passed successfully.")

    # Test Case 3: Invalid Schema JSON (Expected: FAIL)
    print("\n--- Test Case 3: Invalid Schema JSON (Expected: FAIL) ---")
    code, stdout, stderr = run_validator([invalid_schema_json_path])
    print(f"Exit Code: {code}")
    if code == 0 or "[ERROR]" not in stdout:
        print("[FAIL] Test Case 3 did not fail schema validation as expected.")
        print(f"stdout:\n{stdout}\nstderr:\n{stderr}")
        tests_failed += 1
    else:
        print("[PASS] Test Case 3 failed as expected.")

    # Test Case 4: Invalid Link JSON (Expected: FAIL)
    print("\n--- Test Case 4: Invalid Link JSON (Expected: FAIL) ---")
    code, stdout, stderr = run_validator([invalid_link_json_path])
    print(f"Exit Code: {code}")
    if code == 0 or "[ERROR] URL is unreachable" not in stdout:
        print("[FAIL] Test Case 4 did not detect unreachable URL as expected.")
        print(f"stdout:\n{stdout}\nstderr:\n{stderr}")
        tests_failed += 1
    else:
        print("[PASS] Test Case 4 failed as expected.")

    # Test Case 5: Invalid ZIP JSON (Expected: FAIL)
    print("\n--- Test Case 5: Invalid ZIP JSON (Expected: FAIL) ---")
    code, stdout, stderr = run_validator([invalid_zip_json_path])
    print(f"Exit Code: {code}")
    if code == 0 or "is not a valid ZIP archive format" not in stdout:
        print("[FAIL] Test Case 5 did not detect invalid ZIP format as expected.")
        print(f"stdout:\n{stdout}\nstderr:\n{stderr}")
        tests_failed += 1
    else:
        print("[PASS] Test Case 5 failed as expected.")

    # Test Case 6: Duplicate Slug JSON (Expected: FAIL)
    print("\n--- Test Case 6: Duplicate Slug JSON (Expected: FAIL) ---")
    code, stdout, stderr = run_validator([duplicate_slug_json_path])
    print(f"Exit Code: {code}")
    if code == 0 or "Duplicate slug detected" not in stdout:
        print("[FAIL] Test Case 6 did not detect duplicate slug as expected.")
        print(f"stdout:\n{stdout}\nstderr:\n{stderr}")
        tests_failed += 1
    else:
        print("[PASS] Test Case 6 failed as expected.")

    # Clean up temporary test directory
    print(f"\n[*] Cleaning up temporary test directory: {test_dir}")
    try:
        shutil.rmtree(test_dir)
    except Exception as e:
        print(f"[WARNING] Failed to clean up {test_dir}: {e}")

    # Summary
    if tests_failed > 0:
        print(f"\n[FAIL] Test suite completed with {tests_failed} failures.")
        sys.exit(1)
    else:
        print("\n[SUCCESS] All test suite test cases completed successfully.")
        sys.exit(0)

if __name__ == "__main__":
    main()
