# Simple offline todo CLI (no external deps)
import json, argparse, os

DB = os.path.join(os.path.dirname(__file__), 'todo.json')

def load():
    if not os.path.exists(DB): return []
    with open(DB,'r',encoding='utf-8') as f: return json.load(f)

def save(items):
    with open(DB,'w',encoding='utf-8') as f: json.dump(items,f,indent=2)

def add(text):
    items = load()
    items.append({'text':text,'done':False})
    save(items)
    return len(items)

def list_items():
    return load()

def done(idx):
    items = load()
    if idx < 1 or idx > len(items): raise IndexError('bad index')
    items[idx-1]['done'] = True
    save(items)

def main(argv=None):
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest='cmd')
    p_add = sub.add_parser('add'); p_add.add_argument('text')
    sub.add_parser('list')
    p_done = sub.add_parser('done'); p_done.add_argument('index', type=int)
    ns = p.parse_args(argv)
    if ns.cmd=='add': print(add(ns.text))
    elif ns.cmd=='list':
        for i, it in enumerate(list_items(), start=1):
            print(f"{i}. [{'x' if it['done'] else ' '}] {it['text']}")
    elif ns.cmd=='done': done(ns.index)
    else: p.print_help()

if __name__ == '__main__':
    main()
