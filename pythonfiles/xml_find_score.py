import sys
import xml.etree.ElementTree as etree


def get_attr_number(node: etree.Element) -> int:
    # Score contribution of current tag = number of its attributes.
    score = len(node.attrib)
    # Add scores from all descendants (depth-first recursion).
    for child in node:
        score += get_attr_number(child)
    return score


def main() -> None:
    # First line is N: number of XML lines that follow.
    n = int(input().strip())
    xml = ""
    for _ in range(n):
        # Concatenate lines to rebuild the XML document.
        xml += input().strip()

    # Parse the XML string into an ElementTree.
    tree = etree.ElementTree(etree.fromstring(xml))
    root = tree.getroot()
    # Print total attribute score for the whole tree.
    print(get_attr_number(root))


if __name__ == "__main__":
    # Standard script entry point.
    main()
