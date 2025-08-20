import argparse, csv

def main():
    parser = argparse.ArgumentParser(prog="tracker!",
                                     usage="Personal use.",
                                     description="description",)
    parser.add_argument("--value", type=int, help="value.", default=1000)
    parser.add_argument("--category", type=str, help="category.", default='travel')
    parser.add_argument("--indir", type=str, help="Directory to csv")
    args = parser.parse_args()
    data = [args.value, args.category]

    try:
        with open(args.indir, mode='a', newline='') as file:
            csv_writer = csv.writer(file)
            csv_writer.writerow(data)
    except Exception as e:
        print(f"{e}")

if __name__ == "__main__":
    main()