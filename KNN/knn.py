import csv

COLUMNS = {

}


def dist(a, b):
    d = 0


def classify_knn(training_filename, testing_filename, k):
    with open(training_filename, "r") as f:
        train_set = list(csv.DictReader(f))

    with open(testing_filename, "r") as f:
        test_set = list(csv.DictReader(f))

    for row in test_set:

    return []


if __name__ == "__main__":
    classify_knn("heart-failure.csv", "heart-failure-test.csv", 1)
