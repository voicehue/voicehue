import unittest
import audit

class CaptionChecks(unittest.TestCase):
    def test_original_recordings(self):
        r = audit.read_fixture()
        self.assertEqual(len(r), 27)
        self.assertEqual(sum(bool(t['raw_transcript']) for t in r.values()), 23)
        review = {k:audit.check_fields(k,r[k]['raw_transcript']) for k in audit.RULES}
        self.assertEqual({k:v for k,v in review.items() if v}, {'zh-2':['请','电梯']})

    def test_good_floor_numbers_do_not_imply_a_good_caption(self):
        self.assertEqual(audit.check_fields('zh-2','请在五楼换电梯，去三楼。'), [])
        self.assertTrue(audit.check_fields('zh-2','请在三楼换电梯，去五楼。'))

    def test_days_in_reverse_order(self):
        self.assertTrue(audit.check_fields('ru-1','на четверг со вторника'))

    def test_embedded_number(self):
        self.assertTrue(audit.check_fields('it-1','apre alle 150'))
        self.assertTrue(audit.check_fields('fr-2','18h15'))

    def test_cutoff(self):
        self.assertTrue(audit.check_fields('pt-1','crianças de até 12 anos'))
        self.assertTrue(audit.check_fields('ja-2','会議は金曜日までです'))

    def test_budget(self):
        self.assertEqual(audit.margin(5856,6000,300),-156)
        self.assertEqual(audit.margin(4075,6000,300),1625)
        self.assertEqual(audit.margin(5700,6000,300),0)
        with self.assertRaises(ValueError):
            audit.margin(100,500,510)

if __name__ == '__main__':
    unittest.main()
