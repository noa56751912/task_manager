tasks = []
task_id_counter = 1

def tools_get_tasks(filters=None):
    if filters is None:
        return tasks
    result = tasks
    for key, value in filters.items():
        result = [t for t in result if t.get(key) == value]
    return result

def tools_add_task(task):
    global task_id_counter
    task['id'] = task_id_counter
    tasks.append(task)
    task_id_counter += 1
    return task

def tools_update_task(task_id, updates):
    for task in tasks:
        if task['id'] == task_id:
            task.update(updates)
            return task
    return None

def tools_delete_task(task_id):
    global tasks
    length_before = len(tasks)
    tasks = [t for t in tasks if t['id'] != task_id]
    return len(tasks) < length_before