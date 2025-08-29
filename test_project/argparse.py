import argparse
# create the parser
parser = argparse.ArgumentParser(description="simple example of argparse")

parser.add_argument('name',help='your name')
parser.add_argument('age',type=int,help='your age')

parser.add_argument('--gentder',choices=['male','famale'],default=male,help='your gender')
parser.add_argument('--height',type=float,default=170.0,help='your height in cm')

args = parser.parse_args()


print(f"hello {args.name}, age {args.age}")



