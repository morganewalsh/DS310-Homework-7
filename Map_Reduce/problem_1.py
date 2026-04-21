from mrjob.job import MRJob
import sys

class problem_1(MRJob):

    def mapper(self, _, line):        
        drop_friends_list = line.split(";")[0]
        fields = drop_friends_list.split(",")

        for field in fields:
            if "@" in field:
                #selecting index 1 to just get email domain name
                email_domain = field.split('@')[1]
                yield email_domain, 1
                break
    def reducer(self, email_domain, counts):
        yield email_domain, sum(counts)
       
if __name__ == '__main__':
    problem_1.run()