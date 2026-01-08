from argparse import ArgumentParser

# create an instance of ArgumentParser
p = ArgumentParser()

# add all options that are supported by this script
p.add_argument('--output', '-o', required=True, help='Output file path')
p.add_argument('--text', '-t', required=True, help='The text to output file')

# now parse the parameters according the definition above
args = p.parse_args()

# open file for writing and put the output the text from console
with open(args.output, 'w') as f:
    f.write(args.text+'\n')

# dump the output text that is written to the file
print(f'Wrote "{args.text}" to file {args.output} !')


