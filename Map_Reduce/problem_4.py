from mrjob.job import MRJob
import sys

class problem_4(MRJob):

    def mapper(self, _, line):        
        drop_friends_list = line.split(";")[0]
        fields = drop_friends_list.split(",")
        birthday = fields[3]
        birth_year = int(birthday[:4])
        group_list = fields[4:]
        older_than = 1  if birth_year <= 1963 else 0

        for group in group_list:
            if "@" not in group and group.strip() != "":
                group_number = group.strip()
                yield group_number, older_than


    def reducer(self, group_number, old_member_count):
        yield group_number, sum(old_member_count)
        
if __name__ == '__main__':
    problem_4.run()