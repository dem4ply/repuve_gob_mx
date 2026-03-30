#!/usr/bin/env python
# -*- coding: utf-8 -*-
import unittest
from chibi_atlas import Chibi_atlas
from tests.test_basic import Test_repuve_gob_mx
from repuve_gob_mx.models import Repuve
from chibi_elasticsearch.unittests import patch_doc_save



class Test_test_plate_search( Test_repuve_gob_mx ):
    def setUp( self ):
        super().setUp()
        self.browser.reset()

    def test_navegation_test_plate( self ):
        form = { 'plate': self.plate }
        result = self.browser.get( form )
        self.assertTrue( result )
        self.assertIsInstance( result, Chibi_atlas )
        self.assertIn( 'vin', result )
        self.assertTrue( result.vin )
        self.assertIn( 'plate', result )
        self.assertEqual( result.plate, self.plate )

        pdfs = self.browser.download_pdf( form )
        self.assertTrue( pdfs )

    @unittest.skip( "no siempre pasa por razones" )
    def test_navegation_test_vin( self ):
        form = { 'vin': self.vin }
        result = self.browser.get( form )
        self.assertIn( 'vin', result )
        self.assertEqual( result.vin, self.vin )

        pdfs = self.browser.download_pdf( form )
        self.assertTrue( pdfs )

    @patch_doc_save
    def test_data_from_site_can_transform_to_elasticmodel( self, save ):
        form = { 'plate': self.plate }
        result = self.browser.get( form )
        self.assertIn( 'plate', result )
        self.assertEqual( result.plate, self.plate )
        model = Repuve( **result )
        self.assertEqual( model.plate, result.plate )
