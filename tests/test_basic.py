import unittest
from repuve_gob_mx import repuve_gob_mx


class Test_repuve_gob_mx( unittest.TestCase ):
    @classmethod
    def setUpClass( cls ):
        cls.browser = repuve_gob_mx

    def setUp( self ):
        self.plate = "NXL4025"
        self.vin = "T1BF1K1EU306304"

        self.assertTrue( self.plate, "se tiene que asignar la placa" )
        self.assertTrue( self.vin, "se tiene que asignar el vin" )

    @classmethod
    def tearDownClass( cls ):
        cls.browser.close()
