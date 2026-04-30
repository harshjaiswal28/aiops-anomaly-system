from src.parsers.openstack_parser import parse_openstack

def route_parser(log, log_type):

    if log_type == "openstack":
        return parse_openstack(log)

    return None