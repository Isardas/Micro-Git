import os
import hashlib

UGIT_DIR=".ugit"


def init():
    os.makedirs(UGIT_DIR, exist_ok=True)
    os.makedirs(f"{UGIT_DIR}/objects", exist_ok=True)

def hash_objects(data: bytes, object_type: str = 'blob'):
    digest = hashlib.sha1(data).hexdigest()
    os.makedirs(f"{UGIT_DIR}/objects/{digest[:2]}", exist_ok=True)
    type_data = object_type.encode() + b"\x00" + data

    with open(f"{UGIT_DIR}/objects/{digest[:2]}/{digest[2:]}", "wb") as out_file:
        out_file.write(type_data)
    return digest

def get_object(object_id):
    with open(f"{UGIT_DIR}/objects/{object_id[:2]}/{object_id[2:]}", "r") as read_file:
        return read_file.read()
