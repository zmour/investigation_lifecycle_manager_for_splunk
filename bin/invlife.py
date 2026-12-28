import json

MC = "/servicesNS/nobody/missioncontrol/public/v2"


def _v(row, *keys):
    for k in keys:
        v = row.get(k)
        if isinstance(v, list):
            v = v[0] if v else None
        if v not in (None, ""):
            return str(v)
    return ""


def add_artifact(service, row):
    inv, typ, val = _v(row, "inv_id"), _v(row, "type"), _v(row, "value")
    if not inv or not val:
        return []
    return [("POSTJSON", MC + "/investigations/" + inv + "/artifacts", {"type": typ, "value": val}, "add " + typ + " " + val)]


def split(service, row):
    inv, move = _v(row, "inv_id"), row.get("move") or []
    move = [m for m in (move if isinstance(move, list) else [move]) if m]
    if not inv or not move:
        return []
    name = _v(row, "inv_name") + " (part 2)"
    return [("POSTJSON", MC + "/investigations", {"name": name, "findings": move, "description": "Split from investigation " + inv},
             "new investigation '" + name + "' with " + str(len(move)) + " finding(s)")]


def purge(service, row):
    inv = _v(row, "inv_id")
    if not inv:
        return []
    return [("DELETE", MC + "/investigations/" + inv, {}, "delete investigation " + _v(row, "inv_name"))]


OPS = {"add_artifact": add_artifact, "split": split, "purge": purge}


if __name__ == "__main__":
    from restops import make_command, dispatch
    import sys
    dispatch(make_command(OPS), sys.argv, sys.stdin, sys.stdout, __name__)
