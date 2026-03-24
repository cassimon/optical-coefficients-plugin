def test_importing_north_tool():
    # this will raise an exception if pydantic model validation fails
    from optical_coefficients_plugin.north_tools import north_entry_point

    expected_id = 'optical-coefficients-plugin-my-north-tool'
    assert (
        north_entry_point.id_url_safe == expected_id
        or north_entry_point.id == 'nomad-north-optical-coefficients-plugin'
    ), 'NORTHTool entry point has incorrect id or id_url_safe'
