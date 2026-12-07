from app.permissions import permissions

def check_access(role, action):
    if role not in permissions:
        raise ValueError(f"Неизвестная роль")
    elif action in permissions[role]:
        return True
    else:
        raise PermissionError(f"Роль {role} не имеет право выполнять действие {action}")