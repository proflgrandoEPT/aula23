import unittest
from app import app

class AppTestCase(unittest.TestCase):
    def setUp(self):
        # Configura o cliente de teste do Flask
        self.app = app.test_client()
        self.app.testing = True

    def test_home_status_code(self):
        """Verifica se a rota '/' retorna status 200"""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_home_content(self):
        """Verifica se o conteúdo esperado aparece na página"""
        response = self.app.get('/')
        self.assertIn(b"Olá, Flask está rodando!", response.data)

if __name__ == '__main__':
    unittest.main()
