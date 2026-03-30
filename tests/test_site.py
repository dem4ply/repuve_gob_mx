#!/usr/bin/env python
# -*- coding: utf-8 -*-
import unittest
from repuve_gob_mx import repuve_gob_mx


class Test_repuve_gob_mx( unittest.TestCase ):
    def setUp( self ):
        pass

    def tearDown( self ):
        pass

    def test_should_have_the_expected_url( self ):
        expected = 'https://www2.repuve.gob.mx:8443/ciudadania/'
        self.assertEqual( str( repuve_gob_mx ), expected )
