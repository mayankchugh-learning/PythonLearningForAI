import xml.etree.ElementTree as etree

# Global counter required by the HackerRank starter template.
# It stores the maximum nesting depth discovered during traversal.
maxdepth = 0


def depth(elem, level):
    # Use the global variable so recursive calls share one counter.
    global maxdepth
    # In this specific stub style, we start with depth(root, -1).
    # When level equals current maxdepth, it means we reached a new depth
    # for the first time, so we advance maxdepth by 1.
    if level == maxdepth:
        maxdepth += 1
    # DFS traversal: each child is one level deeper than current node.
    for child in elem:
        depth(child, level + 1)


if __name__ == "__main__":
    # First input line: number of lines that form the XML document.
    n = int(input())
    xml = ""
    for _ in range(n):
        # Rebuild the XML string exactly as multiple input lines.
        # Newline is appended to preserve original structure.
        xml = xml + input() + "\n"
    # Parse reconstructed text into an XML tree.
    tree = etree.ElementTree(etree.fromstring(xml))
    # For this challenge, root depth is considered 0.
    # With this increment rule, calling with -1 yields correct final depth.
    depth(tree.getroot(), -1)
    # Print the maximum nesting depth.
    print(maxdepth)
