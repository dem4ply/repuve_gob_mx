from elasticsearch_dsl import Document, field
from chibi_elasticsearch import Chibi_model
# from chibi_hybrid import Class_property
from chibi_elasticsearch.snippet import build_index_name
from chibi_elasticsearch.analyzers import (
    name as name_analizer,
    name_space )
from elasticsearch_dsl import field, InnerDoc
from chibi_elasticsearch.models import Chibi_model
from chibi_elasticsearch.snippet import build_index_name


class Report_info( InnerDoc ):
    color = field.Keyword()
    message = field.Keyword()


class Repuve( Chibi_model ):
    assembly_plant = field.Text(
        analyzer=name_analizer,
        fields={
            'space': field.Text( analyzer=name_space ),
        } )

    axis_number = field.Text(
        analyzer=name_analizer,
        fields={
            'space': field.Text( analyzer=name_space ),
        } )

    body_class = field.Keyword()
    brand = field.Keyword()
    cilinder_number = field.Keyword()
    complementary = field.Text(
        analyzer=name_analizer,
        fields={
            'space': field.Text( analyzer=name_space ),
        } )

    displacement_cc_l = field.Keyword()
    door_number = field.Keyword()
    entity_registered = field.Keyword()
    incription_hour = field.Keyword()
    incription_date = field.Keyword()
    registration_date = field.Keyword()

    institution_registered = field.Text(
        analyzer=name_analizer,
        fields={
            'space': field.Text( analyzer=name_space ),
        } )

    site_update_at = field.Keyword()

    fgj = field.Object( Report_info )
    legal_notice = field.Object( Report_info )
    ocra = field.Object( Report_info )
    steal_usa_can = field.Object( Report_info )

    model = field.Keyword()
    model_year = field.Integer()

    observations = field.Text(
        analyzer=name_analizer,
        fields={
            'space': field.Text( analyzer=name_space ),
        } )

    origin_country = field.Keyword()
    plate = field.Keyword()
    registration_certificate_id = field.Keyword()
    registration_certificate_number = field.Keyword()
    vehicle_type = field.Keyword()
    version = field.Keyword()
    vin = field.Keyword()
