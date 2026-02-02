# -*- coding: utf-8 -*-

"""
boto3 IAM Basics - EXAMPLE SOLUTION
Learn to use Python SDK for AWS IAM operations

This module contains the completed implementations of three functions that
correspond to the AWS CLI commands you learned in the previous tutorial:

1. list_iam_users()     -> aws iam list-users
2. get_iam_user()       -> aws iam get-user --user-name NAME
3. list_user_policies() -> aws iam list-attached-user-policies --user-name NAME

This is the reference implementation for instructors and testing purposes.
"""

import boto3


def list_iam_users(boto_ses: boto3.Session) -> list:
    """
    List all IAM users in the AWS account.

    Corresponding CLI command: aws iam list-users

    Args:
        boto_ses: boto3.Session object with configured credentials

    Returns:
        list: A list of IAM user dictionaries

    Implementation steps:
    1. Create an IAM client using boto_ses.client('iam')
    2. Call client.list_users() to get the response
    3. Extract and return the 'Users' list from the response

    Reference:
    https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/iam/client/list_users.html
    """
    client = boto_ses.client('iam')
    response = client.list_users()
    return response['Users']


def get_iam_user(boto_ses: boto3.Session, user_name: str) -> dict:
    """
    Get detailed information about a specific IAM user.

    Corresponding CLI command: aws iam get-user --user-name NAME

    Args:
        boto_ses: boto3.Session object
        user_name: The name of the IAM user to retrieve

    Returns:
        dict: A dictionary containing the user's detailed information

    Implementation steps:
    1. Create an IAM client using boto_ses.client('iam')
    2. Call client.get_user(UserName=user_name) to get the response
    3. Extract and return the 'User' dictionary from the response

    Note:
    - CLI parameter --user-name maps to boto3 parameter UserName (PascalCase)
    - Response structure is {'User': {...}}, you need to return response['User']

    Reference:
    https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/iam/client/get_user.html
    """
    client = boto_ses.client('iam')
    response = client.get_user(UserName=user_name)
    return response['User']


def list_user_policies(boto_ses: boto3.Session, user_name: str) -> list:
    """
    List all managed policies attached to a specific IAM user.

    Corresponding CLI command: aws iam list-attached-user-policies --user-name NAME

    Args:
        boto_ses: boto3.Session object
        user_name: The name of the IAM user

    Returns:
        list: A list of attached policy dictionaries

    Implementation steps:
    1. Create an IAM client using boto_ses.client('iam')
    2. Call client.list_attached_user_policies(UserName=user_name) to get the response
    3. Extract and return the 'AttachedPolicies' list from the response

    Note:
    - CLI action "list-attached-user-policies" maps to boto3 method "list_attached_user_policies"
    - Hyphens become underscores - this is the universal CLI-to-boto3 conversion rule

    Reference:
    https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/iam/client/list_attached_user_policies.html
    """
    client = boto_ses.client('iam')
    response = client.list_attached_user_policies(UserName=user_name)
    return response['AttachedPolicies']
