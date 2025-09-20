#!/usr/bin/python3

import argparse
import json
from datetime import datetime
import math

TASKS_FILE = 'tasks.json'
tasks = []

def add_task(args):
    next_id = max([task['id'] for task in tasks]) + 1 if tasks else 1
    new_task = {
        'id': next_id,
        'description': args.description,
        'status': 'todo',
        'createdAt': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'updatedAt': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    tasks.append(new_task)
    with open(TASKS_FILE, 'w+') as f:
        json.dump(tasks, f, indent=2)


def update_task(args):
    target = [(i, task) for i, task in enumerate(tasks) if task['id'] == args.id]
    if not target:
        print('Task with id ' + str(args.id) + ' does not exist.')
        return
    
    i, task = target[0]
    task['description'] = args.description
    task['updatedAt'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    tasks[i] = task

    with open(TASKS_FILE, 'w+') as f:
        json.dump(tasks, f, indent=2)


def delete_task(args):
    target = [i for i, task in enumerate(tasks) if task['id'] == args.id]
    if not target:
        print('Task with id ' + str(args.id) + ' does not exist.')
        return
    
    i = target[0]
    tasks.pop(i)

    with open(TASKS_FILE, 'w+') as f:
        json.dump(tasks, f, indent=2)


def mark_in_progress_task(args):
    target = [(i, task) for i, task in enumerate(tasks) if task['id'] == args.id]
    if not target:
        print('Task with id ' + str(args.id) + ' does not exist.')
        return
    
    i, task = target[0]
    task['status'] = 'in-progress'
    task['updatedAt'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    tasks[i] = task

    with open(TASKS_FILE, 'w+') as f:
        json.dump(tasks, f, indent=2)


def mark_done_task(args):
    target = [(i, task) for i, task in enumerate(tasks) if task['id'] == args.id]
    if not target:
        print('Task with id ' + str(args.id) + ' does not exist.')
        return
    
    i, task = target[0]
    task['status'] = 'done'
    task['updatedAt'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    tasks[i] = task

    with open(TASKS_FILE, 'w+') as f:
        json.dump(tasks, f, indent=2)


def list_tasks(args):
    if not tasks:
        print('No tasks in current to-do list.  Add one with task-cli add [new task name].')
        return
    
    target = [task for task in tasks if (args.status == None or task['status'] == args.status)]
    if not target:
        print('No tasks of status ' + args.status + ' in current to-do list.  Try searching for tasks of another status.')
        return
    
    max_id = max([task['id'] for task in target])
    id_len = max(4, math.floor(max_id)+1)
    desc_len = max([len(task['description']) for task in target])
    # | ID # | Status | Description          | Date Created | Date Updated | 
    print('| ID #'.rjust(id_len), 
          'Status'.ljust(11), 
          'Description'.ljust(desc_len), 
          'Date Created'.ljust(19),
          'Date Updated'.ljust(19) + ' |',
           sep=' | ')
    
    for task in target:
        status = ''
        if task['status'] == 'todo':
            status = 'To Do'
        elif task['status'] == 'in-progress':
            status = 'In Progress'
        else:
            status = 'Done!'

        print('| ' + str(task['id']).rjust(id_len), 
              status.ljust(11), 
              task['description'].ljust(desc_len), 
              task['createdAt'], 
              task['updatedAt'] + ' |', 
              sep=' | ')


try: 
    with open(TASKS_FILE, 'r+') as f:
        tasks = json.load(f)
except:
    # with open(TASKS_FILE, 'w+') as f:
    #     json.dump([], f)
    pass

parser = argparse.ArgumentParser()
subparsers = parser.add_subparsers(dest='cmd', required=True)

parser_add = subparsers.add_parser('add', help='Adds a task to the to-do list with the given description')
parser_add.add_argument('description', help='Description of the task to be added')
parser_add.set_defaults(func=add_task)

parser_update = subparsers.add_parser('update', help='Updates a task with the given ID number from the to-do list with the given description')
parser_update.add_argument('id', type=int, help='ID number of the task to be updated')
parser_update.add_argument('description', help='New description of the task to be updated')
parser_update.set_defaults(func=update_task)

parser_delete = subparsers.add_parser('delete', help='Deletes a task with the given ID number from the to-do list')
parser_delete.add_argument('id', type=int, help='ID number of the task to be deleted')
parser_delete.set_defaults(func=delete_task)

parser_mip = subparsers.add_parser('mark-in-progress', help='Marks a task as "In Progress" with the given ID number from the to-do list')
parser_mip.add_argument('id', type=int, help='ID number of the task to mark as \"In Progress\"')
parser_mip.set_defaults(func=mark_in_progress_task)

parser_markdone = subparsers.add_parser('mark-done', help='Marks a task as "In Progress" with the given ID number from the to-do list')
parser_markdone.add_argument('id', type=int, help='ID number of the task to mark as \"Done\"')
parser_markdone.set_defaults(func=mark_done_task)

parser_list = subparsers.add_parser('list', help='Lists all tasks in the to-do list, optionally filtering by task status')
parser_list.add_argument('status', choices=['todo', 'in-progress', 'done', None], default=None, nargs='?',
                         help='Filter tasks by status ("todo", "in-progress", "done") to list.  If this argument is empty, then lists all tasks.')
parser_list.set_defaults(func=list_tasks)

args = parser.parse_args()

if hasattr(args, 'func'):
    args.func(args)








