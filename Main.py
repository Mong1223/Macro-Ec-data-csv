from ArgParser import parse_arguments
from ReportFactory import ReportGenerator


def main():
    args = parse_arguments()
    print(args)
    generator = ReportGenerator()

    generator.generate_report(args.files, args.report)


if __name__ =='__main__':
    main()