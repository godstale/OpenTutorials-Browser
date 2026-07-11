#!/usr/bin/env python3
import os
import sys
import json
import argparse
import urllib.request
import urllib.error
import zipfile
from urllib.parse import urlparse

def check_url(url, timeout=10):
    """
    Checks the reachability of a URL using HTTP HEAD request,
    falling back to GET request if HEAD fails with 403, 405, or 501.
    """
    headers = {
        'User-Agent': 'OpenTutorials-Validator/1.0 (Mozilla/5.0)'
    }
    
    # Try HEAD request first
    try:
        req = urllib.request.Request(url, headers=headers, method='HEAD')
        with urllib.request.urlopen(req, timeout=timeout) as response:
            if response.status in (200, 201, 204, 301, 302):
                return True, f"HEAD request succeeded with status {response.status}"
    except urllib.error.HTTPError as e:
        # If server doesn't support HEAD or forbids it, fallback to GET
        if e.code in (403, 405, 501):
            pass
        else:
            return False, f"HEAD request failed with HTTP status {e.code}: {e.reason}"
    except urllib.error.URLError as e:
        return False, f"HEAD request failed with connection error: {e.reason}"
    except Exception as e:
        return False, f"HEAD request failed with error: {str(e)}"
        
    # Fallback to GET request
    try:
        req = urllib.request.Request(url, headers=headers, method='GET')
        with urllib.request.urlopen(req, timeout=timeout) as response:
            if response.status in (200, 201, 204, 301, 302):
                return True, f"GET request succeeded with status {response.status}"
            else:
                return False, f"GET request failed with status {response.status}"
    except urllib.error.HTTPError as e:
        return False, f"GET request failed with HTTP status {e.code}: {e.reason}"
    except urllib.error.URLError as e:
        return False, f"GET request failed with connection error: {e.reason}"
    except Exception as e:
        return False, f"GET request failed with error: {str(e)}"

def validate_courses_json(json_path, schema_path=None, skip_link_check=False):
    """
    Validates a courses.json file against the schema and checks downloadUrl reachability.
    """
    print(f"[*] Starting validation of: {json_path}")
    
    # 1. Check if files exist
    if not os.path.exists(json_path):
        print(f"[ERROR] Target JSON file not found: {json_path}")
        return False

    # 2. Parse JSON syntax
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"[ERROR] JSON syntax error in {json_path}: {e}")
        return False
    except Exception as e:
        print(f"[ERROR] Failed to read/parse {json_path}: {e}")
        return False

    # 3. Determine and load schema
    if not schema_path:
        # Check if $schema is specified in the JSON file
        schema_ref = data.get("$schema")
        if schema_ref:
            # Resolve relative schema path from the JSON file's directory
            base_dir = os.path.dirname(os.path.abspath(json_path))
            schema_path = os.path.abspath(os.path.join(base_dir, schema_ref))
        else:
            # Default fallback relative to repo root (assuming tools/validate_index.py)
            repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            schema_path = os.path.join(repo_root, "schemas", "course-index.schema.json")
            
    print(f"[*] Using schema file: {schema_path}")
    if not os.path.exists(schema_path):
        print(f"[ERROR] Schema file not found: {schema_path}")
        return False

    try:
        with open(schema_path, 'r', encoding='utf-8') as f:
            schema = json.load(f)
    except Exception as e:
        print(f"[ERROR] Failed to read/parse schema file {schema_path}: {e}")
        return False

    # 4. JSON Schema Validation
    try:
        import jsonschema
        try:
            jsonschema.validate(instance=data, schema=schema)
            print("[INFO] JSON Schema validation: PASS")
        except jsonschema.exceptions.ValidationError as e:
            print(f"[ERROR] Schema validation failed at path '{'.'.join(str(p) for p in e.path)}': {e.message}")
            return False
    except ImportError:
        print("[WARNING] 'jsonschema' library not found. Skipping schema validation.")
        print("[WARNING] Please install jsonschema: pip install jsonschema")
        # Manual check for basic fields if jsonschema is not available
        required_root = ["version", "lastUpdated", "courses"]
        for field in required_root:
            if field not in data:
                print(f"[ERROR] Missing required root field: {field}")
                return False
        
        required_course = ["slug", "title", "description", "version", "downloadUrl", "category", "target_age"]
        for idx, course in enumerate(data.get("courses", [])):
            for field in required_course:
                if field not in course:
                    print(f"[ERROR] Course at index {idx} missing required field: {field}")
                    return False

    # 5. Semantic checks (Unique slug, Link reachability / Local file path)
    courses = data.get("courses", [])
    slugs = set()
    errors = 0

    base_dir = os.path.dirname(os.path.abspath(json_path))

    for idx, course in enumerate(courses):
        slug = course.get("slug")
        title = course.get("title", f"Index {idx}")
        print(f"\n[*] Checking course: {title} (slug: {slug})")
        
        # Check unique slug
        if slug:
            if slug in slugs:
                print(f"  [ERROR] Duplicate slug detected: '{slug}'")
                errors += 1
            slugs.add(slug)

        # Check downloadUrl
        download_url = course.get("downloadUrl")
        if not download_url:
            print("  [ERROR] downloadUrl is empty or missing")
            errors += 1
            continue

        parsed_url = urlparse(download_url)
        # If it's a web URL (starts with http/https)
        if parsed_url.scheme in ('http', 'https'):
            if skip_link_check:
                print(f"  [INFO] Skipping link reachability check for: {download_url}")
            else:
                print(f"  [INFO] Checking reachability of URL: {download_url}")
                success, msg = check_url(download_url)
                if success:
                    print(f"  [PASS] URL is reachable. ({msg})")
                else:
                    print(f"  [ERROR] URL is unreachable. Details: {msg}")
                    errors += 1
        else:
            # Local file path
            # downloadUrl is a URI, so if it's file:// or just a relative path
            local_path = download_url
            if parsed_url.scheme == 'file':
                # Convert file URL to path
                # On Windows, need to handle slash directions and potential drive letters
                local_path = download_url.replace("file:///", "").replace("file://", "")
                
            # If path is relative, resolve it against the directory containing courses.json
            if not os.path.isabs(local_path):
                # Replace url style forward slashes with os-appropriate path separators if needed
                local_path_normalized = local_path.replace("/", os.sep)
                abs_path = os.path.abspath(os.path.join(base_dir, local_path_normalized))
            else:
                abs_path = os.path.abspath(local_path)
                
            print(f"  [INFO] Checking local file path: {abs_path}")
            if os.path.exists(abs_path):
                print(f"  [PASS] Local file exists: {abs_path}")
                # [B4] Check ZIP file integrity if it's a zip file
                if abs_path.lower().endswith('.zip'):
                    print(f"  [INFO] Checking ZIP file integrity for: {abs_path}")
                    if zipfile.is_zipfile(abs_path):
                        try:
                            with zipfile.ZipFile(abs_path) as zf:
                                # Test zip archive integrity
                                test_result = zf.testzip()
                                if test_result is None:
                                    print("  [PASS] ZIP archive is valid and intact.")
                                else:
                                    print(f"  [ERROR] ZIP archive is corrupted. First bad file: {test_result}")
                                    errors += 1
                        except Exception as e:
                            print(f"  [ERROR] Failed to read ZIP archive: {e}")
                            errors += 1
                    else:
                        print("  [ERROR] File exists but is not a valid ZIP archive format.")
                        errors += 1
            else:
                print(f"  [ERROR] Local file does not exist: {abs_path}")
                errors += 1

    if errors > 0:
        print(f"\n[FAIL] Validation finished with {errors} error(s).")
        return False
    else:
        print("\n[SUCCESS] All checks passed successfully.")
        return True

def main():
    parser = argparse.ArgumentParser(description="Validate courses.json registry against schema and check links/files.")
    parser.add_argument("index_file", nargs="?", default="courses.json", help="Path to courses.json file (default: courses.json)")
    parser.add_argument("--schema", help="Path to course-index.schema.json (default: taken from $schema in index_file or schemas/course-index.schema.json)")
    parser.add_argument("--skip-link-check", action="store_true", help="Skip HTTP link reachability check")
    
    args = parser.parse_args()
    
    success = validate_courses_json(
        json_path=args.index_file,
        schema_path=args.schema,
        skip_link_check=args.skip_link_check
    )
    
    if not success:
        sys.exit(1)
    else:
        sys.exit(0)

if __name__ == "__main__":
    main()
