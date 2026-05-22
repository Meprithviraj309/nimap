from typing import List

ROLE_PERMISSIONS = {
    "admin": [
        "documents.create",
        "documents.read",
        "documents.delete",
        "roles.manage",
        "users.manage",
        "rag.index",
        "rag.search",
    ],
    "uploader": [
        "documents.create",
        "documents.read",
        "rag.index",
        "rag.search",
    ],
    "viewer": [
        "documents.read",
        "rag.search",
    ],
}


def get_permissions_for_roles(role_names: List[str]) -> List[str]:
    result: set[str] = set()
    for role in role_names:
        result.update(ROLE_PERMISSIONS.get(role, []))
    return sorted(result)
