import unittest
from dataset_catalog_agent import *
class T(unittest.TestCase):
 def test_schema_types(self):
  s=schema_of(DATASETS[0]); self.assertEqual(s["device_id"],"int"); self.assertEqual(s["temp"],"float")
 def test_fingerprint_stable(self):
  self.assertEqual(fingerprint(DATASETS[0]),fingerprint(DATASETS[0]))
 def test_fingerprint_differs(self):
  self.assertNotEqual(fingerprint(DATASETS[0]),fingerprint(DATASETS[1]))
 def test_search_column(self): self.assertEqual(search_catalog("temp"),["sensor_readings"])
 def test_search_name(self): self.assertIn("devices",search_catalog("device"))
 def test_join_found(self):
  self.assertTrue(any(j["on"]=="device_id" for j in join_candidates()))
 def test_empty_rows(self): self.assertRaises(ValueError,schema_of,{"name":"x","rows":[]})
if __name__=="__main__": unittest.main()
