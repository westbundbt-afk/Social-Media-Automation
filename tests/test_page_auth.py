import ast, unittest
from unittest.mock import Mock
script=open("publish_social.py",encoding="utf-8").read()
tree=ast.parse(script)
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ("facebook_page_token","post_to_facebook")]
class TestPageToken(unittest.TestCase):
 def setUp(self):
  self.requests=Mock()
  self.ns={"requests":self.requests,"FB_PAGE_ID":"page-123","FB_PAGE_ACCESS_TOKEN":"","META_ACCESS_TOKEN":"user-token","GRAPH_BASE":"https://graph.facebook.com/v23.0","json":__import__("json")}
  exec(compile(ast.Module(body=nodes,type_ignores=[]),"publish_social.py","exec"), self.ns)
 def test_existing_page_token(self):
  self.requests.get.return_value.json.return_value={"id":"page-123"}
  self.assertEqual(self.ns["facebook_page_token"](),"user-token")
 def test_page_token_derived(self):
  self.requests.get.side_effect=[Mock(**{"json.return_value":{"id":"user-456"}}),Mock(**{"json.return_value":{"data":[{"id":"unrelated","access_token":"wrong"},{"id":"page-123","access_token":"right"}]}}),Mock(**{"json.return_value":{"id":"page-123"}})]
  self.assertEqual(self.ns["facebook_page_token"](),"right")
 def test_explicit_wrong_page_rejected(self):
  self.ns["FB_PAGE_ACCESS_TOKEN"]="wrong-page-token"
  self.requests.get.return_value.json.return_value={"id":"other"}
  self.assertFalse(self.ns["post_to_facebook"]("image","caption"))
  self.requests.post.assert_not_called()
 def test_both_publication_calls_use_page_token(self):
  self.ns["FB_PAGE_ACCESS_TOKEN"]="page-token"
  self.requests.get.return_value.json.return_value={"id":"page-123"}
  self.requests.post.side_effect=[Mock(**{"json.return_value":{"id":"photo"}}),Mock(**{"json.return_value":{"id":"post"}})]
  self.assertTrue(self.ns["post_to_facebook"]("image","caption"))
  for call in self.requests.post.call_args_list: self.assertEqual(call.kwargs["data"]["access_token"],"page-token")
if __name__=="__main__": unittest.main()
