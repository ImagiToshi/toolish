from faker import Faker


class FakeUserGenerator:
    def __init__(self, locale="zh_CN"):
        self.fake = Faker(locale)

    def generate_user(self, gender=None, adult_only=False):

        if gender == "male":
            name = self.fake.name_male()
            gender_text = "男"

        elif gender == "female":
            name = self.fake.name_female()
            gender_text = "女"

        else:
            name = self.fake.name()
            gender_text = self.fake.random_element(["男", "女"])

        return {
            "姓名": name,
            "性别": gender_text,
            "生日": str(
                self.fake.date_of_birth(minimum_age=18)
                if adult_only
                else self.fake.date_of_birth()
            ),
            "手机号": self.fake.phone_number(),
            "地址": self.fake.address().replace("\n", ""),
            "职业": self.fake.job(),
            "公司": self.fake.company(),
        }
