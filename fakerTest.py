from faker import Faker
#faker 외부 라이브러리 내의 Faker 클래스를 불러오기

fake = Faker("ko-KR")
fname = fake.name() #테스트용 더미 데이터를 생성할 때 사용하는 라이브러리
print(fname)


fake.address()
faddr = fake.address()
print(faddr)

flist = []
for i in range(30):
    fn = fake.name()
    fa = fake.address()
    fp = fake.postcode()
    fpn = fake.phone_number()
    flist.append(fn)
    flist.append(fa)
    flist.append(fp)
    flist.append(fpn)
print('\n'.join(flist))

