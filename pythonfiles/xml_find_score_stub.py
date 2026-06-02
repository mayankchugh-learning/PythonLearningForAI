import sys
import xml.etree.ElementTree as etree


def get_attr_number(node):
    # Current node score = count of keys in attrib dictionary.
    score = len(node.attrib)
    # Recursively add each child subtree score.
    for child in node:
        score += get_attr_number(child)
    return score


if __name__ == '__main__':
    # The first line contains N and is not needed afterward.
    sys.stdin.readline()
    # Read remaining input as the XML content.
    xml = sys.stdin.read()
    # Parse XML, then print total attribute score.
    tree = etree.ElementTree(etree.fromstring(xml))
    root = tree.getroot()
    print(get_attr_number(root))
