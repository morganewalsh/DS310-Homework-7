from mrjob.job import MRJob
from mrjob.step import MRStep
import sys

class problem_2(MRJob):
    def steps(self):
            return [
                  	MRStep(mapper = self.mapper_1,
                           	reducer = self.reducer_1),
                                                   		
                    MRStep(mapper = self.mapper_2,
                           	       reducer = self.reducer_2)
            ]

    def mapper_1(self, _, line):
        drop_friends_list = line.split(";")[0]
        fields = drop_friends_list.split(',')
        for field in fields[4:]:
             if "@" in field:
                  email_domain = field.split('@')[1]
                  yield email_domain, 1
                  break

    def reducer_1(self, email_domain, counts):
        yield email_domain, sum(counts)

    
    def mapper_2(self, email_domain, count):        
        #sending all counts to one reducer so it can find the max
        yield None, (count, email_domain)


    def reducer_2(self, _, domain_rank):
        yield max(domain_rank)

        
if __name__ == '__main__':
    problem_2.run()