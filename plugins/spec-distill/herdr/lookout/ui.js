// 여러 화면이 함께 쓰는 조각.
import { svg } from "gpui-kit";

// 글자 크기는 여섯 단계만 쓴다(설계 §5).
export const SIZE = { page: 22, lead: 15, section: 14, body: 13, aside: 12, mark: 11 };

// 직접 그린 아이콘(한 색 선 그림 · 24×24). 경로는 herdr 홈 기준이다.
export function icon(name, size = 16) {
  return svg(`mods/lookout/icons/${name}.svg`).size(size).flex_none();
}
