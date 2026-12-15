# Chay dung thu tu trong thu-tu.txt; cac ca khac bi bo
import pytest
from tcp_ga.junit import junit_id
@pytest.hookimpl(trylast=True)
def pytest_collection_modifyitems(items):
    vt={l.rstrip("\n"):i for i,l in enumerate(open(".github/thu-tu.txt"))}
    items[:]=sorted((x for x in items if junit_id(x.nodeid) in vt), key=lambda x: vt[junit_id(x.nodeid)])
    print("\nSO CA CHAY LAI:",len(items),"cuoi:",items[-1].nodeid)
