import { Input } from "@chakra-ui/react"
import type { ComponentProps } from "react"

export type InputProps = ComponentProps<typeof Input>

export function InputGroup(props: InputProps) {
  return <Input {...props} />
}
