import os

def ft_tqdm(lst: range) -> None:
    """osモジュールのみで実装したtqdm"""
    total = len(lst)
    interval = total // 20

    # terminal size取得
    try:
        width, _ = os.get_terminal_size()
    except OSError:
        width = 60

    progress_width = width * 3 // 5 
    for i, elem in enumerate(lst):
        if i % interval and i != total-1:
           yield elem 
           continue
        progress = (i + 1) / total

        bar_length = int(progress_width * progress)
        bar = '█' * bar_length + ' ' * (progress_width - bar_length)
        percentage = int(progress * 100)

        print(f'{percentage}%|{bar}| {i}/{total}', end='\r', flush=True)

        yield elem

    print()
