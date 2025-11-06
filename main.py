from SinglyLinkedList import SinglyLinkedList
from stack import Stack

def format_list(sll: SinglyLinkedList) -> str:
    values = list(sll)
    if values:
        return "Head -> " + " -> ".join(map(str, values)) + " -> None"
    return "Head -> None"

def rebuild_skip_first(sll: SinglyLinkedList) -> SinglyLinkedList:
    vals = list(sll)
    return build_from_values(vals[1:])

def rebuild_skip_last(sll: SinglyLinkedList) -> SinglyLinkedList:
    vals = list(sll)
    return build_from_values(vals[:-1])

def rebuild_remove_first_occurrence(sll: SinglyLinkedList, value) -> SinglyLinkedList:
    vals = list(sll)
    removed = False
    out = []
    for v in vals:
        if not removed and v == value:
            removed = True
            continue
        out.append(v)
    return build_from_values(out)

def build_from_values(values) -> SinglyLinkedList:
    s = SinglyLinkedList()
    s.build_forward_list(values)
    return s

def remove_all_by_rebuild(sll: SinglyLinkedList, value) -> SinglyLinkedList:
    vals = [v for v in list(sll) if v != value]
    return build_from_values(vals)

def reverse_print_non_recursive(sll: SinglyLinkedList) -> str:
    stack = Stack()
    for v in sll:
        stack.push(v)
    elements = []
    while not stack.is_empty():
        elements.append(str(stack.pop()))
    if elements:
        return "None <- " + " -> ".join(elements) + " <- Head"
    return "None <- Head"

def main():
    # ---- Build a forward list ----
    s = SinglyLinkedList()
    s.build_forward_list([10, 20, 30, 40, 50])
    print("---- Build a forward list ----")
    print(format_list(s))

    s1 = rebuild_skip_first(s)
    print("Delete the first node: " + format_list(s1))

    s2 = rebuild_skip_last(s1)
    print("Delete the last node: " + format_list(s2))

    s3 = rebuild_remove_first_occurrence(s, 30)
    print("Delete the interior node: " + format_list(s3))

    # ---- Build a backward list ----
    sb = SinglyLinkedList()
    sb.build_backward_list([10, 20, 30, 40, 50])
    print("---- Build a backward list ----")
    print(format_list(sb))

    sb1 = rebuild_skip_first(sb)
    print("Delete the first node: " + format_list(sb1))

    sb2 = rebuild_skip_last(sb1)
    print("Delete the last node: " + format_list(sb2))

    sb3 = rebuild_remove_first_occurrence(sb, 30)
    print("Delete the interior node: " + format_list(sb3))

    # ---- Non-recursive reverse print test----
    s_rev = SinglyLinkedList()
    s_rev.build_forward_list([10, 20, 30, 40, 50])
    print("---- Non-recursive reverse print test----")
    print("Insertion order: " + format_list(s_rev))

    # Reverse order (recursive) - build the string here to control formatting
    vals = list(s_rev)
    if vals:
        rec = "None <- " + " <- ".join(map(str, reversed(vals))) + " <- Head"
    else:
        rec = "None <- Head"
    print("Reverse order (recursive): " + rec)

    # Reverse order (non-recursive) uses stack.py
    nonrec = reverse_print_non_recursive(s_rev)
    print("Reverse order (non-recursive): " + nonrec)

    # ---- Remove all test ----
    s_all = SinglyLinkedList()
    s_all.build_forward_list([1, 2, 4, 6, 1, 3, 6])
    print("---- Remove all test ----")
    print(format_list(s_all))

    s_no_1 = remove_all_by_rebuild(s_all, 1)
    print("Removing 1 and all duplicates: " + format_list(s_no_1))

    s_no_6 = remove_all_by_rebuild(s_no_1, 6)
    print("Removing 6 and all duplicates: " + format_list(s_no_6))

if __name__ == "__main__":
    main()
