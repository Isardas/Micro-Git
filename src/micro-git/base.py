import os
import data

def is_ignored(path: str):
    split_path = path.split('/')
    if data.UGIT_DIR in split_path or "__pycache__" in split_path or ".git" in split_path:
        return True
    return False

def commit(message: str):
    message = f"tree {write_tree()}\n\n{message}"
    return data.hash_objects(message.encode(), "commit")

def write_tree(directory = '.'):
    with os.scandir(directory) as it:
        entries = []
        for entry in it:
            full = f'{directory}/{entry.name}'
            if is_ignored(full):
                continue
            print(full)
            if entry.is_file(follow_symlinks=False):
                object_type = 'blob'
                with open(full, 'rb') as read_file:
                    object_id = data.hash_objects(read_file.read(), object_type)
            elif entry.is_dir(follow_symlinks=False):
                object_type = 'tree'
                object_id = write_tree(full)
            else:
                continue

            print(object_id)
            entries.append((object_id, entry.name, object_type))

    tree_data = "\n".join(f'{object_type} {object_id} {name}' for object_id, name, object_type  in sorted(entries))
    return data.hash_objects(tree_data.encode(), 'tree')
