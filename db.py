users = {}

def save_user(user_id, tag):
    users[user_id] = {
        "tag": tag,
        "sub1": False,
        "sub2": False
    }

def get_user(user_id):
    return users.get(user_id)