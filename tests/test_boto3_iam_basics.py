# -*- coding: utf-8 -*-

"""
boto3 IAM Basics - Test File

Run tests: mise run test OR pytest tests/test_boto3_iam_basics.py -v

IMPORTANT: Before running the tests, you need to:
1. Make sure ~/.aws/credentials is configured
2. Change YOUR_IAM_USER_NAME below to your actual IAM user name
3. If you're using a named profile, change AWS_PROFILE to your profile name
"""

import pytest
import boto3

from learn_aws_cli_and_api_basic.boto3_iam_basics import (
    list_iam_users,
    get_iam_user,
    list_user_policies,
)

# ============================================================
# IMPORTANT: Configure these values before running tests!
# ============================================================

# Change this to your own IAM user name
# This should be the same user you used in the AWS CLI tutorial
YOUR_IAM_USER_NAME = "your_user_name_here"  # <-- Change this!

# Change this to your AWS profile name if you're using a named profile
# If you removed [default] in the CLI tutorial, you MUST set this
# Example: AWS_PROFILE = "yourname_admin"
AWS_PROFILE = None  # <-- Change this if using named profile!

AWS_REGION = "us-east-1"


@pytest.fixture
def boto_ses():
    """
    Create a boto3 Session fixture.

    This fixture is used by all test functions.

    If AWS_PROFILE is set above, it will use that profile.
    Otherwise, it uses the default credential resolution order:
    1. Environment variables AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY
    2. Profile specified by AWS_PROFILE environment variable
    3. The default profile in ~/.aws/credentials

    If you don't have a default profile and didn't set AWS_PROFILE above,
    you can set the environment variable before running tests:
    export AWS_PROFILE=yourname_admin
    """
    if AWS_PROFILE is not None:
        return boto3.Session(profile_name=AWS_PROFILE, region_name=AWS_REGION)
    else:
        return boto3.Session(region_name="us-east-1")


class TestListIamUsers:
    """Tests for the list_iam_users function"""

    def test_returns_list(self, boto_ses):
        """
        Test 1: Function should return a list

        This is the most basic test - verify the return type is correct.
        """
        users = list_iam_users(boto_ses)
        assert isinstance(users, list), "list_iam_users should return a list"

    def test_list_not_empty(self, boto_ses):
        """
        Test 2: The returned list should not be empty

        Your AWS account has at least one IAM user (the one you're using).
        """
        users = list_iam_users(boto_ses)
        assert len(users) > 0, "Your account should have at least one IAM user"

    def test_your_user_exists(self, boto_ses):
        """
        Test 3: Your IAM user should be in the list

        This test verifies that YOUR_IAM_USER_NAME exists in the returned list.
        If this test fails, check that you've set YOUR_IAM_USER_NAME correctly.
        """
        if YOUR_IAM_USER_NAME == "your_user_name_here":
            pytest.skip("Please change YOUR_IAM_USER_NAME to your IAM user name first")

        users = list_iam_users(boto_ses)
        user_names = [user["UserName"] for user in users]
        assert YOUR_IAM_USER_NAME in user_names, (
            f"User '{YOUR_IAM_USER_NAME}' not found in users list. "
            f"Found users: {user_names}"
        )


class TestGetIamUser:
    """Tests for the get_iam_user function"""

    def test_returns_dict(self, boto_ses):
        """
        Test 1: Function should return a dict

        Uses your IAM user name for testing.
        """
        if YOUR_IAM_USER_NAME == "your_user_name_here":
            pytest.skip("Please change YOUR_IAM_USER_NAME to your IAM user name first")

        user = get_iam_user(boto_ses, YOUR_IAM_USER_NAME)
        assert isinstance(user, dict), "get_iam_user should return a dict"

    def test_user_has_correct_name(self, boto_ses):
        """
        Test 2: The returned user info should contain the correct UserName

        Verifies the API response structure is correct.
        """
        if YOUR_IAM_USER_NAME == "your_user_name_here":
            pytest.skip("Please change YOUR_IAM_USER_NAME to your IAM user name first")

        user = get_iam_user(boto_ses, YOUR_IAM_USER_NAME)
        assert user["UserName"] == YOUR_IAM_USER_NAME, (
            f"Expected UserName to be '{YOUR_IAM_USER_NAME}', "
            f"but got '{user.get('UserName')}'"
        )


class TestListUserPolicies:
    """Tests for the list_user_policies function"""

    def test_returns_list(self, boto_ses):
        """
        Test 1: Function should return a list
        """
        if YOUR_IAM_USER_NAME == "your_user_name_here":
            pytest.skip("Please change YOUR_IAM_USER_NAME to your IAM user name first")

        policies = list_user_policies(boto_ses, YOUR_IAM_USER_NAME)
        assert isinstance(policies, list), "list_user_policies should return a list"

    def test_admin_has_policies(self, boto_ses):
        """
        Test 2: If your user has Admin privileges, it should have at least one policy

        In the previous tutorial, you should have attached the AdministratorAccess
        policy to your IAM user. If this test fails, your user might not have
        any managed policies attached.
        """
        if YOUR_IAM_USER_NAME == "your_user_name_here":
            pytest.skip("Please change YOUR_IAM_USER_NAME to your IAM user name first")

        policies = list_user_policies(boto_ses, YOUR_IAM_USER_NAME)
        # Note: This assertion assumes your user has attached policies
        # If your user has no policies, this test will fail (as expected)
        assert len(policies) > 0, (
            f"User '{YOUR_IAM_USER_NAME}' should have at least one attached policy. "
            "If this test fails, make sure you attached a policy in the previous tutorial."
        )
