from lxml import etree

from reqif.helpers.lxml import (
    lxml_is_self_closed_tag,
    lxml_stringify_namespaced_children,
)


def test__02_stringify_namespaced_children__01_basic() -> None:
    expected_string = "\n<reqif-xhtml:div>--</reqif-xhtml:div>\n"

    spec_type_string = f"""\
<THE-VALUE xmlns:reqif-xhtml="http://www.w3.org/1999/xhtml">\
{expected_string}\
</THE-VALUE>
"""
    spec_type_xml = etree.fromstring(spec_type_string)
    string = lxml_stringify_namespaced_children(spec_type_xml)

    assert string == expected_string


def test__02_stringify_namespaced_children__02_nested_tags_and_attrs() -> None:
    expected_string = """
AA<reqif-xhtml:div>\
11<reqif-xhtml:span attr="FOO">--</reqif-xhtml:span>22\
</reqif-xhtml:div>BB
"""

    spec_type_string = f"""\
<THE-VALUE xmlns:reqif-xhtml="http://www.w3.org/1999/xhtml">\
{expected_string}\
</THE-VALUE>
"""
    spec_type_xml = etree.fromstring(spec_type_string)
    string = lxml_stringify_namespaced_children(spec_type_xml)

    assert string == expected_string


def test__is_self_closed_tag() -> None:
    spec_type_string = """\
<THE-VALUE>\
Text
</THE-VALUE>
"""
    spec_type_xml = etree.fromstring(spec_type_string)
    assert lxml_is_self_closed_tag(spec_type_xml) is False

    spec_type_string = """\
<THE-VALUE></THE-VALUE>
"""
    spec_type_xml = etree.fromstring(spec_type_string)
    assert lxml_is_self_closed_tag(spec_type_xml) is True

    spec_type_string = """\
<THE-VALUE/>
"""
    spec_type_xml = etree.fromstring(spec_type_string)
    assert lxml_is_self_closed_tag(spec_type_xml) is True


def test__02_stringify_namespaced_children__03_multiple_namespaces() -> None:
    expected_string = """
<reqif-xhtml:div><reqif-xhtml:span>TEST_XHTML_CONTENT</reqif-xhtml:span></reqif-xhtml:div>
"""

    spec_type_string = f"""\
<THE-VALUE xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:reqif-xhtml="http://www.w3.org/1999/xhtml">\
{expected_string}\
</THE-VALUE>
"""
    spec_type_xml = etree.fromstring(spec_type_string)
    string = lxml_stringify_namespaced_children(spec_type_xml)

    assert string == expected_string


def test__02_stringify_namespaced_children__04_roundtrip_reqif_with_xsi() -> None:
    from reqif.parser import ReqIFParser
    from reqif.unparser import ReqIFUnparser

    reqif_xml = """\
<?xml version="1.0" encoding="UTF-8"?>
<REQ-IF xmlns="http://www.omg.org/spec/ReqIF/20110401/reqif.xsd" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:reqif="http://www.omg.org/spec/ReqIF/20110401/reqif.xsd" xmlns:reqif-xhtml="http://www.w3.org/1999/xhtml" xmlns:reqif-common="http://www.prostep.org/reqif" xsi:schemaLocation="http://www.omg.org/spec/ReqIF/20110401/reqif.xsd http://www.omg.org/spec/ReqIF/20110401/reqif.xsd" xml:lang="en">
  <CORE-CONTENT>
    <REQ-IF-CONTENT>
      <DATATYPES>
        <DATATYPE-DEFINITION-XHTML IDENTIFIER="XHTML_DATATYPE_ID" LAST-CHANGE="2021-10-14T00:00:00.000+02:00"/>
      </DATATYPES>
      <SPEC-TYPES>
        <SPEC-OBJECT-TYPE IDENTIFIER="TEST_SPEC_OBJECT_TYPE_ID" LAST-CHANGE="2021-10-14T00:00:00.000+02:00">
          <SPEC-ATTRIBUTES>
            <ATTRIBUTE-DEFINITION-XHTML IDENTIFIER="XHTML_ATTRIBUTE_ID" LAST-CHANGE="2021-10-14T00:00:00.000+02:00">
              <TYPE>
                <DATATYPE-DEFINITION-XHTML-REF>XHTML_DATATYPE_ID</DATATYPE-DEFINITION-XHTML-REF>
              </TYPE>
            </ATTRIBUTE-DEFINITION-XHTML>
          </SPEC-ATTRIBUTES>
        </SPEC-OBJECT-TYPE>
      </SPEC-TYPES>
      <SPEC-OBJECTS>
        <SPEC-OBJECT IDENTIFIER="SPEC_OBJECT_ID" LAST-CHANGE="2026-04-09T10:03:42Z">
          <TYPE>
            <SPEC-OBJECT-TYPE-REF>TEST_SPEC_OBJECT_TYPE_ID</SPEC-OBJECT-TYPE-REF>
          </TYPE>
          <VALUES>
            <ATTRIBUTE-VALUE-XHTML>
              <DEFINITION>
                <ATTRIBUTE-DEFINITION-XHTML-REF>XHTML_ATTRIBUTE_ID</ATTRIBUTE-DEFINITION-XHTML-REF>
              </DEFINITION>
              <THE-VALUE>
                <reqif-xhtml:div>TEST_XHTML_CONTENT</reqif-xhtml:div>
              </THE-VALUE>
            </ATTRIBUTE-VALUE-XHTML>
          </VALUES>
        </SPEC-OBJECT>
      </SPEC-OBJECTS>
    </REQ-IF-CONTENT>
  </CORE-CONTENT>
</REQ-IF>
"""
    bundle = ReqIFParser.parse_from_string(reqif_xml)
    unparsed = ReqIFUnparser.unparse(bundle)
    assert "<reqif-xhtml:div>TEST_XHTML_CONTENT</reqif-xhtml:div>" in unparsed
    assert "<xsi:div>" not in unparsed
