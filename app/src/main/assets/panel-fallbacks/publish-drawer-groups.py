"""Update the shared drawer and Gestures group catalog."""
import fcntl
import json
import os
from pathlib import Path
import sys
import tempfile
from uuid import uuid4


def move(items, item, target):
    if item in items and target in items and item != target:
        index = items.index(target)
        items.remove(item)
        items.insert(index, item)


def update(path, request):
    with path.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            catalog = json.loads(path.read_text())
        except FileNotFoundError:
            catalog = request.get("seed") or {"revision": 0, "groups": []}
        previous = json.dumps(catalog)
        groups = catalog["groups"]
        action = request["action"]
        group_id = request.get("id")
        group = next((entry for entry in groups if entry["id"] == group_id), None)

        if action == "migrate":
            if not catalog.get("gesturesImported"):
                known = {entry["id"] for entry in groups}
                groups.extend(entry for entry in request["groups"] if entry["id"] not in known)
                catalog["gesturesImported"] = True
        elif action == "create":
            group_id = "drawer:" + uuid4().hex
            groups.append({**request["group"], "id": group_id})
        elif action == "edit" and group is not None:
            group.update(request["group"])
        elif action == "delete" and group is not None:
            groups.remove(group)
        elif action == "order-apps" and group is not None:
            move(group["keys"], request["key"], request["target"])
        elif action == "order-groups":
            slots = [i for i, entry in enumerate(groups) if entry["tab"] == request["tab"]]
            by_id = {groups[i]["id"]: groups[i] for i in slots}
            order = list(by_id)
            move(order, group_id, request["target"])
            for index, key in zip(slots, order):
                groups[index] = by_id[key]

        if json.dumps(catalog) != previous or not path.exists():
            catalog["revision"] += 1
            with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as output:
                temporary = Path(output.name)
                try:
                    json.dump(catalog, output, ensure_ascii=False)
                    output.close()
                    os.replace(temporary, path)
                finally:
                    temporary.unlink(missing_ok=True)
        if action in ("order-groups", "order-apps"):
            return json.dumps(catalog, ensure_ascii=False)
        return group_id if action == "create" else None


if __name__ == "__main__":
    directory = Path.home() / ".config/omalauncher/drawer-groups"
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    request = json.loads(sys.argv[1])
    response = update(directory / "catalog.json", request)
    if response and request["action"] == "create" and "request" in request:
        print(json.dumps({"id": response, "request": request["request"]}))
    elif response:
        print(response)
