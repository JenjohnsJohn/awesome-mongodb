def recent(rows, tenant):
    matches = [r for r in rows if r[0] == tenant]
    return [r[2] for r in sorted(matches, key=lambda r: (-r[1], r[2]))]


if __name__ == "__main__":
    assert recent([(1,7,3),(1,7,2)],1) == [2,3]
    assert recent([(1,5,8),(2,9,1)],1) == [8]
    assert recent([(1,5,1),(1,8,2)],1) == [2,1]
    print("All examples passed")
