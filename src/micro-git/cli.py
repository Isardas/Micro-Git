import argparse
import os
import data
import base

def parse_args():
    parser = argparse.ArgumentParser(
            prog="ugit",
            description="micro-git: Python implementation of git",
            epilog="Author: Sujal Suri\nMail: sujalsuri@outlook.com",
            formatter_class=argparse.RawTextHelpFormatter
            )

    subparser = parser.add_subparsers(title="Subcommands for ugit", required=True)

    # ugit init
    parser_init = subparser.add_parser("init", help="Initialize a new ugit repository \nUsage: ugit init")
    parser_init.set_defaults(func=init)

    #ugit hash-object
    parser_hash_object = subparser.add_parser("hash-object", help="generate a sha1 hash of an file stores it as an object and returns the digest")
    parser_hash_object.add_argument("--file", type=str)
    parser_hash_object.set_defaults(func=hash_object)

    #ugit cat-object
    parser_hash_object = subparser.add_parser("cat-file", help="read the file object related to a given hash")
    parser_hash_object.add_argument("--hash", type=str)
    parser_hash_object.set_defaults(func=cat_file)

    # ugit add
    parser_add = subparser.add_parser("add", help="Add new files to the index \nUsage: ugit add <filename>")
    parser_add.set_defaults(func=add)

    # ugit write-tree
    parser_write_tree = subparser.add_parser("write-tree", help="")
    parser_write_tree.add_argument("-path", type=str, required=True)
    parser_write_tree.set_defaults(func=write_tree)

    # ugit get-tree
    parser_write_tree = subparser.add_parser("get-tree", help="")
    parser_write_tree.add_argument("--id", type=str, required=True)
    parser_write_tree.set_defaults(func=get_tree)


    parser_fetch = subparser.add_parser("fetch", help="Fetch repo from remote url\nUsage: ugit fetch <remote> <branch>")
    parser_fetch.add_argument("--remote", "-remote", required=True)
    parser_fetch.add_argument("--branch", "-branch", required=True)
    parser_fetch.set_defaults(func=fetch)

    parser_merge = subparser.add_parser("merge", help="Merge two branches\nUsage: ugit merge <branch>")
    parser_merge.add_argument("-branch", "--branch")
    parser_merge.set_defaults(func=merge)

    parser_branch = subparser.add_parser("branch", help="Create, List, Delete branches\nUsage: ugit branch <option> <branch>")
    parser_branch.add_argument("--operation", choices=["delete", "create", "list", "show-current"], required=True)
    parser_branch.set_defaults(func=branch)

    parser_rebase = subparser.add_parser("rebase", help="Rebase the commit history onto the current branch\nUsage: git rebase <branch>")
    parser_rebase.add_argument("--branch", "-branch")
    parser_rebase.set_defaults(func=rebase)

    parser_commit = subparser.add_parser("commit", help="Commit the unsaved changes to the work tree\nUsage: git commit <message>")
    parser_commit.add_argument("--message", "-m", type=str)
    parser_commit.set_defaults(func=commit)
    return parser.parse_args()

def commit(args):
    hash = base.commit(args.message)
    print(f"committed with hash: {hash}")


def rebase():
    pass

def branch():
    pass

def merge():
    pass

def fetch():
    pass

def print_tree(tree_id):
    with open(f"{data.UGIT_DIR}/objects/{tree_id[:2]}/{tree_id[2:]}", "rb") as read_file: 
        file_type, file_data = read_file.read().split(b'\x00')
    if(file_type.decode() == "blob"):
        print(f"id: {tree_id}, is a blob")
    elif(file_type.decode() == "tree"): # file_type == "tree",  object_type, object_id, name
        children = file_data.decode().split('\n')
        for child in children:
            _, object_id, name = child.split(' ')
            print(f"id: {object_id}, has name: {name}")
            print_tree(object_id)
    elif(file_type.decode() == "commit"):
        print(file_data.decode().split("\n"))
        object_name, object_id = file_data.decode().split("\n")[0].split()
        print(f"commit has id: {object_id}")
        print_tree(object_id)
    else:
        print(type(file_type))
        print(file_type)

def get_tree(args):
    tree_id: str = args.id
    print_tree(tree_id)

def add(args):
    pass

def write_tree(args):
    print(base.write_tree(args.path))

def hash_object(args):
    with open(args.file, "rb") as read_file:
        print(data.hash_objects(read_file.read(), object_type='blob'))


def cat_file(args):
    print(data.get_object(args.hash))

def init(args):
    data.init()
    print(f"Initialize an empty git directory at {os.getcwd()}/{data.UGIT_DIR}")

def main():
    args = parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
