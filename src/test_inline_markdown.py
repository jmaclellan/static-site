import unittest
from inline_markdown import (
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
    extract_markdown_links,
    extract_markdown_images,
)

from textnode import TextNode, TextType


class TestInlineMarkdown(unittest.TestCase):
  def test_split_bold(self):
      node = TextNode("This is **bold** text", TextType.TEXT)
      result = split_nodes_delimiter([node], "**", TextType.BOLD)
      assert result == [
          TextNode("This is ", TextType.TEXT),
          TextNode("bold", TextType.BOLD),
          TextNode(" text", TextType.TEXT),
      ]

  def test_split_italic(self):
      node = TextNode("This is _italic_ text", TextType.TEXT)
      result = split_nodes_delimiter([node], "_", TextType.ITALIC)
      assert result == [
          TextNode("This is ", TextType.TEXT),
          TextNode("italic", TextType.ITALIC),
          TextNode(" text", TextType.TEXT),
      ]

  def test_split_code(self):
      node = TextNode("Use `print()` here", TextType.TEXT)
      result = split_nodes_delimiter([node], "`", TextType.CODE)
      assert result == [
          TextNode("Use ", TextType.TEXT),
          TextNode("print()", TextType.CODE),
          TextNode(" here", TextType.TEXT),
      ]

  def test_invalid_markdown(self):
      node = TextNode("This is **broken markdown", TextType.TEXT)
      try:
          split_nodes_delimiter([node], "**", TextType.BOLD)
          assert False
      except Exception:
          assert True

  def test_extract_markdown_images(self):
      matches = extract_markdown_images(
          "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
      )
      self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

  def test_extract_markdown_links(self):
      matches = extract_markdown_links(
          "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
      )
      self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

  # no images
  def test_split_images_no_images(self):
      node = TextNode("Just plain text", TextType.TEXT)
      self.assertEqual(split_nodes_image([node]), [node])

  # image at start
  def test_image_at_start(self):
      node = TextNode("![img](url) text", TextType.TEXT)
      result = split_nodes_image([node])
      self.assertEqual(
          result,
          [
              TextNode("img", TextType.IMAGE, "url"),
              TextNode(" text", TextType.TEXT),
          ],
      )

  # image at end
  def test_image_at_end(self):
      node = TextNode("text ![img](url)", TextType.TEXT)
      result = split_nodes_image([node])
      self.assertEqual(
          result,
          [
              TextNode("text ", TextType.TEXT),
              TextNode("img", TextType.IMAGE, "url"),
          ],
      )

  # multiple links
  def test_multiple_links(self):
      node = TextNode(
          "[one](url1) and [two](url2)",
          TextType.TEXT,
      )
      result = split_nodes_link([node])
      self.assertEqual(
          result,
          [
              TextNode("one", TextType.LINK, "url1"),
              TextNode(" and ", TextType.TEXT),
              TextNode("two", TextType.LINK, "url2"),
          ],
      )

  def test_text_to_textnodes(self):
      nodes = text_to_textnodes(
          "This is **text** with an _italic_ word and a `code block` and an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://boot.dev)"
      )
      self.assertListEqual(
          [
              TextNode("This is ", TextType.TEXT),
              TextNode("text", TextType.BOLD),
              TextNode(" with an ", TextType.TEXT),
              TextNode("italic", TextType.ITALIC),
              TextNode(" word and a ", TextType.TEXT),
              TextNode("code block", TextType.CODE),
              TextNode(" and an ", TextType.TEXT),
              TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
              TextNode(" and a ", TextType.TEXT),
              TextNode("link", TextType.LINK, "https://boot.dev"),
          ],
          nodes,
      )

if __name__ == "__main__":
    unittest.main()