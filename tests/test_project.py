import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / 'index.html').read_text(encoding='utf-8')
CSS = (ROOT / 'style.css').read_text(encoding='utf-8')
JS = (ROOT / 'app.js').read_text(encoding='utf-8')

class LifeLinkProjectTests(unittest.TestCase):
    def test_01_document_title(self): self.assertIn('<title>LifeLink', HTML)
    def test_02_responsive_viewport(self): self.assertIn('name="viewport"', HTML)
    def test_03_brand_present(self): self.assertIn('Life<span>Link</span>', HTML)
    def test_04_donor_directory_present(self): self.assertIn('id="find"', HTML)
    def test_05_blood_group_filter_present(self): self.assertIn('id="bloodGroup"', HTML)
    def test_06_city_filter_present(self): self.assertIn('id="city"', HTML)
    def test_07_availability_filter_present(self): self.assertIn('id="availability"', HTML)
    def test_08_emergency_action_present(self): self.assertIn('id="openEmergency"', HTML)
    def test_09_donor_registration_action_present(self): self.assertIn('id="openRegister"', HTML)
    def test_10_safety_section_present(self): self.assertIn('id="safety"', HTML)
    def test_11_eight_blood_groups_supported(self):
        self.assertEqual(sum(f'<option>{g}</option>' in HTML for g in ['A+','A-','B+','B-','AB+','AB-','O+','O-']), 8)
    def test_12_sample_donor_records_present(self): self.assertGreaterEqual(JS.count("group:"), 8)
    def test_13_blood_group_filter_logic(self): self.assertIn('d.group===g', JS)
    def test_14_city_filter_logic(self): self.assertIn('d.city.toLowerCase().includes(c)', JS)
    def test_15_availability_filter_logic(self): self.assertIn('d.status===s', JS)
    def test_16_empty_state_logic(self): self.assertIn('No matching donors', JS)
    def test_17_donor_data_persistence(self): self.assertIn("lifelink_donors", JS)
    def test_18_emergency_data_persistence(self): self.assertIn("lifelink_requests", JS)
    def test_19_form_phone_validation(self): self.assertIn('pattern="[0-9+() -]{8,16}"', JS)
    def test_20_mobile_breakpoints(self): self.assertIn('@media(max-width:520px)', CSS)

if __name__ == '__main__': unittest.main(verbosity=2)
