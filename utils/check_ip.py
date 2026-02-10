

class IpInfo:
    def __init__(self, source, ip, asn=None, provider=None, country=None, city=None, domain=None):
        self.source = source
        self.ip = ip
        self.asn = asn
        self.provider = provider
        self.country = country
        self.city = city
        self.domain = domain

    def __str__(self):
        return (f'Источник: {self.source}\n'
                f'{self.ip}\n'
                f'{self.asn}\n'
                f'Провайдер: {self.provider}\n'
                f'Страна: {self.country}\n'
                f'Город: {self.city}\n'
                f'Сайт оператора: {self.domain}\n\n')


def check_ip(ip: str):
    count_point = ip.count(".")
    num_list = ip.split(".")
    if count_point == 3 and len(num_list) == 4 and all(0 <= int(a) <= 255 for a in num_list):
        return True
    return False


def parse_info(info) -> list[IpInfo]:
    result_info = []
    try:
        count = 1
        for inf in info:

            object = IpInfo(
                            source=count,
                            ip=inf.get("ip"),
                            asn=inf.get("asn"),
                            provider=inf.get("as_name") or inf.get("org"),
                            country=inf.get("country_name") or inf.get("country"),
                            city=inf.get("city"),
                            domain=inf.get("as_domain")
                            )
            count += 1
            result_info.append(object)
        return result_info
    except KeyError:
        return str(info)


