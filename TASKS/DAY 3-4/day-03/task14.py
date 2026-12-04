# Task 14: Permission System Using Sets

admin_permissions = {
    "read", "write", "delete", "manage_users"
}

editor_permissions = {
    "read", "write"
}

required_permission = "delete"

if required_permission in editor_permissions:
    print("Action Allowed")
else:
    print("Access Denied")

print("Admin Permissions:", admin_permissions)
print("Editor Permissions:", editor_permissions)
