from django.db import migrations


def update_digit_classifier(apps, schema_editor):
    Project = apps.get_model('MainApp', 'Project')
    Project.objects.filter(slug='handwritten-digit-classifier').update(
        title='Handwritten Digit Classifier',
        summary=(
            'A scikit-learn project that trains a k-nearest neighbors classifier to recognize '
            'handwritten digits and evaluates its predictions with a confusion matrix.'
        ),
        business_problem=(
            'Handwritten digits can be difficult for a computer to distinguish because each '
            'person writes them differently. This project explores how a classifier can map '
            'digit images to labels from 0 to 9 and how evaluation can reveal which digits '
            'are most often confused.'
        ),
        tools_used='Python, scikit-learn, pandas, Matplotlib, Seaborn',
        key_features=(
            'Loads scikit-learn’s handwritten digits dataset, displays sample digit images, '
            'splits the data into training and test sets, and trains a k-nearest neighbors '
            'classifier. It compares predicted labels with expected labels, reports accuracy '
            'and incorrect predictions, and visualizes results in a confusion-matrix heatmap. '
            'The repository also includes Iris classification and linear-regression exercises '
            'using the Diabetes and California Housing datasets.'
        ),
        contribution=(
            'I prepared and split the dataset, trained and evaluated the k-nearest neighbors '
            'model, compared expected and predicted digits, and used a confusion-matrix '
            'visualization to inspect its errors.'
        ),
        challenge=(
            'A single accuracy score does not show which digits the classifier confuses. '
            'The project uses the confusion matrix and incorrect-prediction comparisons to '
            'make those class-by-class errors easier to examine.'
        ),
        lessons_learned=(
            'I learned how to prepare a train/test split, fit and evaluate a scikit-learn '
            'classifier, compare predictions with expected labels, and use a confusion matrix '
            'to understand where a model may need improvement.'
        ),
        github_url='https://github.com/allietobin17/machinelearning_project.git',
    )


class Migration(migrations.Migration):

    dependencies = [
        ('MainApp', '0011_split_langchain_and_n8n_projects'),
    ]

    operations = [
        migrations.RunPython(update_digit_classifier, migrations.RunPython.noop),
    ]
