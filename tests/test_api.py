import os
import pytest
import requests
from dotenv import load_dotenv
import urllib3

load_dotenv()

# Suppress SSL warnings for self-signed certificates (dev/testing)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = os.getenv("BASE_URL", "https://devsfit.vvdntech.com/api-node")
AUTH_TOKEN = os.getenv("AUTH_TOKEN", "")
VERIFY_SSL = os.getenv("VERIFY_SSL", "false").lower() == "true"

COMMON_HEADERS = {
    "Content-Type": "application/json"
}

# ==================== TEST FUNCTIONS ====================
def test_tc001_get_unit_test_filenames_success():
    """TC001: Get Unit Test Filenames - Success | Expected: 200"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "user_abc123",
      "projectId": "proj_xyz456"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data
    assert "data" in response_data
    data_dict = response_data.get("data", {})
    assert "userId" in data_dict
    assert "projectId" in data_dict
    assert "filenames" in data_dict
    assert isinstance(data_dict.get("filenames"), list)

def test_tc002_get_unit_test_filenames_missing_userid_query_parameter():
    """TC002: Get Unit Test Filenames - Missing userId Query Parameter | Expected: 400"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "projectId": "proj_xyz456"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc003_get_unit_test_filenames_missing_projectid_query_parameter():
    """TC003: Get Unit Test Filenames - Missing projectId Query Parameter | Expected: 400"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "user_abc123"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc004_get_unit_test_filenames_both_required_query_parameters_missing():
    """TC004: Get Unit Test Filenames - Both Required Query Parameters Missing | Expected: 400"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {}
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc005_get_unit_test_filenames_empty_string_for_userid():
    """TC005: Get Unit Test Filenames - Empty String for userId | Expected: 400"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "",
      "projectId": "proj_xyz456"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc006_get_unit_test_filenames_no_matching_data_found():
    """TC006: Get Unit Test Filenames - No Matching Data Found | Expected: 404"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "user_abc123",
      "projectId": "proj_nonexistent_789"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 404, f"Expected 404, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc007_get_unit_test_filenames_missing_authorization_header():
    """TC007: Get Unit Test Filenames - Missing Authorization Header | Expected: 401"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS}
    params = {
      "userId": "user_abc123",
      "projectId": "proj_xyz456"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc008_get_unit_test_filenames_invalid_jwt_token():
    """TC008: Get Unit Test Filenames - Invalid JWT Token | Expected: 401"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer invalid_token_xyz"}
    params = {
      "userId": "user_abc123",
      "projectId": "proj_xyz456"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc009_get_unit_test_filenames_expired_jwt_token():
    """TC009: Get Unit Test Filenames - Expired JWT Token | Expected: 401"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer expired_token_xyz"}
    params = {
      "userId": "user_abc123",
      "projectId": "proj_xyz456"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc010_get_unit_test_filenames_malformed_authorization_header_no_bearer_prefix():
    """TC010: Get Unit Test Filenames - Malformed Authorization Header (No 'Bearer' prefix) | Expected: 401"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": AUTH_TOKEN}
    params = {
      "userId": "user_abc123",
      "projectId": "proj_xyz456"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc011_get_unit_test_filenames_whitespace_only_projectid():
    """TC011: Get Unit Test Filenames - Whitespace-only projectId | Expected: 400"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "user_abc123",
      "projectId": "   "
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc012_get_unit_test_filenames_extra_unknown_query_parameter():
    """TC012: Get Unit Test Filenames - Extra Unknown Query Parameter | Expected: 200"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "user_abc123",
      "projectId": "proj_xyz456",
      "extraParam": "shouldBeIgnored"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data

def test_tc013_get_unit_test_filenames_data_integrity_and_schema_validation():
    """TC013: Get Unit Test Filenames - Data Integrity and Schema Validation | Expected: 200"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "user_abc123",
      "projectId": "proj_xyz456"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert isinstance(response_data.get("success"), bool)
    assert isinstance(response_data.get("message"), str)
    data = response_data.get("data", {})
    assert "userId" in data
    assert isinstance(data.get("userId"), str)
    assert "projectId" in data
    assert isinstance(data.get("projectId"), str)
    assert "sessionId" in data
    assert isinstance(data.get("sessionId"), str)
    assert "name" in data
    assert isinstance(data.get("name"), str)
    assert "repo_url" in data
    assert isinstance(data.get("repo_url"), str)
    assert "filenames" in data
    assert isinstance(data.get("filenames"), list)

def test_tc014_get_unit_test_filenames_performance_with_large_filename_array():
    """TC014: Get Unit Test Filenames - Performance with Large Filename Array | Expected: 200"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "user_perf_test",
      "projectId": "proj_large_data"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert response.elapsed.total_seconds() < 2.0, f"Response time {response.elapsed.total_seconds()}s exceeded performance threshold"

def test_tc015_get_unit_test_filenames_sequential_load_test():
    """TC015: Get Unit Test Filenames - Sequential Load Test | Expected: 200"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "user_abc123",
      "projectId": "proj_xyz456"
    }
    for i in range(50):
        response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
        assert response.status_code == 200, f"Request {i+1}/50 failed: Expected 200, got {response.status_code} | {response.text[:200]}"
        assert "success" in response.json()

def test_tc016_get_unit_test_filenames_case_sensitivity_check():
    """TC016: Get Unit Test Filenames - Case Sensitivity Check | Expected: 404"""
    url = f"{BASE_URL}/unittestcases"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "userId": "User_abc123",
      "projectId": "Proj_xyz456"
    }
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    assert response.status_code == 404, f"Expected 404, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "success" in response_data
    assert "message" in response_data