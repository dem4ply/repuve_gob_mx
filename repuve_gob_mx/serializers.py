from marshmallow import Schema, INCLUDE, fields


class Report_info( Schema ):
    color = fields.String()
    message = fields.String()

    class Meta:
        unknown = INCLUDE


class FGJ( Report_info ):
    pass


class OCRA( Report_info ):
    pass


class Steal_usa_can( Report_info ):
    pass


class Legal_notices( Report_info ):
    pass


class Repuve( Schema ):
    model_year = fields.String( data_key='año modelo' )
    body_class = fields.String( data_key='clase' )
    complementary = fields.String( data_key='datos complementarios' )
    entity_registered = fields.String( data_key='entidad que emplacó' )
    incription_date = fields.String( data_key='fecha de inscripción' )
    incription_hour = fields.String( data_key='hora de inscripción' )
    site_update_at = fields.String(
        data_key='fecha de última actualización' )
    registration_certificate_id = fields.String(
        data_key='folio de constancia de inscripción' )
    brand = fields.String( data_key='marca' )
    model = fields.String( data_key='modelo' )
    cilinder_number = fields.String( data_key='número de cilindros' )
    registration_certificate_number = fields.String(
        data_key='número de constancia de inscripción (nci)' )
    axis_number = fields.String( data_key='número de ejes' )
    vin = fields.String(
        data_key='número de identificación vehicular (niv)' )
    door_number = fields.String( data_key='número de puertas' )
    observations = fields.String( data_key='observaciones' )
    origin_country = fields.String( data_key='país de origen' )
    plate = fields.String( data_key='placa' )
    assembly_plant = fields.String( data_key='planta de ensamble' )
    vehicle_type = fields.String( data_key='tipo' )
    version = fields.String( data_key='versión' )
    displacement_cc_l = fields.String( data_key='desplazamiento (cc/l)' )
    registration_date = fields.String( data_key='fecha de emplacado' )
    registration_date = fields.String( data_key='fecha de emplacado' )
    institution_registered = fields.String(
        data_key='institución que lo inscribió' )


    fgj = FGJ()
    ocra = OCRA()
    steal_usa_can = Steal_usa_can()
    legal_notice = Legal_notices()

    class Meta:
        unknown = INCLUDE
